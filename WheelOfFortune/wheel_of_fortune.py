# -*- coding: utf-8 -*-
"""Колесо фортуны — выбор фильма.

Как работает:
  1. Добавляете названия фильмов (кнопка «Добавить» или Enter).
  2. Нажимаете «Крутить» (или пробел, или клик по колесу).
  3. Колесо крутится, замедляется и останавливается на случайном секторе.
  4. Выпавшый фильм подсвечивается, показывается карточка с конфетти,
     затем фильм удаляется из списка — и так далее.
  5. Когда остаётся один фильм, он объявляется победителем.

Вся графика рисуется через Pillow (сглаживание, градиенты, тени),
интерфейс — на tkinter/ttk.  Запуск:  python wheel_of_fortune.py
"""

from __future__ import annotations

import ctypes
import math
import random
import sys
import time
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

try:
    from PIL import Image, ImageTk
except ImportError:  # понятное сообщение вместо длинного трейсбека
    print("Для работы нужен Pillow:\n"
          r"  .venv\Scripts\python.exe -m pip install pillow")
    raise SystemExit(1)

import graphics as G
import theme as T
import widgets as W


def enable_dpi_awareness() -> None:
    """Windows: иначе на экранах с масштабированием 125–200% всё мыльное."""
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)   # per-monitor v2
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def work_area(root: tk.Tk) -> tuple[int, int]:
    """Размер рабочего стола без панели задач (в физических пикселях)."""
    if sys.platform == "win32":
        try:
            class RECT(ctypes.Structure):
                _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                            ("right", ctypes.c_long), ("bottom", ctypes.c_long)]
            rect = RECT()
            # SPI_GETWORKAREA = 0x0030
            if ctypes.windll.user32.SystemParametersInfoW(0x0030, 0,
                                                          ctypes.byref(rect), 0):
                return rect.right - rect.left, rect.bottom - rect.top
        except Exception:
            pass
    return root.winfo_screenwidth(), root.winfo_screenheight()


def ease_out_cubic(t: float) -> float:
    return 1.0 - (1.0 - t) ** 3


class WheelApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.scale = max(1.0, min(2.0, root.winfo_fpixels("1i") / 96.0))
        W.SCALE = self.scale
        # если окно не влезает в экран (ноутбуки, масштаб 150%) — уменьшаем колесо
        _w, work_h = work_area(root)
        self.canvas_px = min(W.px(T.CANVAS),
                             max(W.px(430), work_h - W.px(140)))
        self.k = self.canvas_px / (T.CANVAS * self.scale)
        self.r_sector = T.R_SECTOR * self.scale * self.k
        self.r_rim = T.R_RIM * self.scale * self.k

        # данные
        self.movies: list[str] = []
        self.hues: list[float] = []
        self._hue_seq = 0

        # состояние колеса
        self.mode = "idle"              # idle | spin | celebrate
        self.rotation = 0.0
        self.dirty = True
        self._master: Image.Image | None = None
        self._master_key: tuple | None = None
        self._master_xy = (0, 0)

        # анимация
        self._spin_start = 0.0
        self._rot_from = 0.0
        self._rot_to = 0.0
        self._seg = 360.0
        self._last_cross = 0
        self._tick_from = -1.0
        self._ptr_idx = 10
        self._winner_idx: int | None = None
        self._celebrate_start = 0.0
        self._glow: Image.Image | None = None
        self._confetti: G.Confetti | None = None
        self._card_base: Image.Image | None = None
        self._card_view: Image.Image | None = None
        self._fade = 1.0
        self._dt = 0.016
        self._rot_cache: tuple[float, Image.Image, object] | None = None

        root.title("Колесо фортуны — выбор фильма")
        root.configure(bg=T.BG)
        root.resizable(False, False)

        self._make_fonts()
        self._setup_ttk()
        self._build_ui()
        self._build_layers()
        self._rebuild_wheel()
        self._refresh_list()
        self._set_status("Добавьте фильмы и нажмите «Крутить»", T.MUTED)
        self._fit_to_screen()

        self._last_frame = time.monotonic()
        root.after(T.FRAME_MS, self._loop)

    def _fit_to_screen(self) -> None:
        """Окно не должно уезжать за панель задач: при нехватке высоты
        уменьшаем колесо, затем ставим окно по центру рабочего стола."""
        self.root.update_idletasks()
        wa_w, wa_h = work_area(self.root)
        caption = W.px(32)      # заголовок окна
        gap = W.px(24)
        for _ in range(12):
            self.root.update_idletasks()
            need = self.root.winfo_reqheight() + caption + gap
            if need <= wa_h:
                break
            rows = int(self.listbox.cget("height"))
            if rows > 6:        # сначала ужимаем список — он растягивается легко
                self.listbox.config(height=rows - 1)
                continue
            self._resize_canvas(max(W.px(340), self.canvas_px - (need - wa_h) - 4))
        self.root.update_idletasks()
        w, h = self.root.winfo_reqwidth(), self.root.winfo_reqheight()
        x = max(0, (wa_w - w) // 2)
        y = max(0, (wa_h - h - caption) // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def _resize_canvas(self, size_px: int) -> None:
        self.canvas_px = size_px
        self.k = size_px / (T.CANVAS * self.scale)
        self.r_sector = T.R_SECTOR * self.scale * self.k
        self.r_rim = T.R_RIM * self.scale * self.k
        self.canvas.config(width=size_px, height=size_px)
        self.canvas.delete("all")
        self._build_layers()
        self.status.config(wraplength=size_px)
        self._master_key = None
        self._rebuild_wheel()

    # ────────────────────────────────────────────────────────────── шрифты
    def _make_fonts(self) -> None:
        def f(size, bold=False):
            return tkfont.Font(family="Segoe UI", size=size,
                               weight="bold" if bold else "normal")
        self.f_caps = f(9, True)
        self.f_ui = f(11)
        self.f_entry = f(12)
        self.f_list = f(11)
        self.f_small = f(10)
        self.f_status = f(15, True)

    def _setup_ttk(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Wheel.Vertical.TScrollbar", background=T.FIELD,
                        troughcolor=T.PANEL, bordercolor=T.PANEL,
                        arrowcolor=T.MUTED, relief="flat", darkcolor=T.FIELD,
                        lightcolor=T.FIELD, arrowsize=W.px(12))
        style.map("Wheel.Vertical.TScrollbar",
                  background=[("active", T.SLATE), ("pressed", T.SLATE_DK)])

    # ──────────────────────────────────────────────────────────────── UI
    def _build_ui(self) -> None:
        pad = W.px(16)

        self._icon = ImageTk.PhotoImage(G.build_icon(W.px(64)))
        try:
            self.root.iconphoto(True, self._icon)
        except tk.TclError:      # иконка — украшение, без неё тоже работает
            pass

        left = tk.Frame(self.root, bg=T.BG)
        left.grid(row=0, column=0, padx=(pad, W.px(4)), pady=pad, sticky="n")

        tk.Label(left, text="К О Л Е С О   Ф О Р Т У Н Ы", bg=T.BG, fg=T.MUTED,
                 font=self.f_caps).pack(anchor="w", pady=(0, W.px(4)))

        self.canvas = tk.Canvas(left, width=self.canvas_px,
                                height=self.canvas_px, bg=T.BG,
                                highlightthickness=0, bd=0, cursor="hand2")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", lambda _e: self.spin())

        self.status = tk.Label(left, text="", bg=T.BG, fg=T.ACCENT,
                               font=self.f_status, wraplength=self.canvas_px,
                               justify="center")
        self.status.pack(pady=(W.px(8), 0))

        right = tk.Frame(self.root, bg=T.PANEL)
        right.grid(row=0, column=1, padx=(W.px(4), pad), pady=pad, sticky="nsew")
        inner = tk.Frame(right, bg=T.PANEL)
        inner.pack(padx=W.px(18), pady=W.px(18), fill="both", expand=True)

        tk.Label(inner, text="С П И С О К   Ф И Л Ь М О В", bg=T.PANEL,
                 fg=T.MUTED, font=self.f_caps).pack(anchor="w")

        row = tk.Frame(inner, bg=T.PANEL)
        row.pack(fill="x", pady=(W.px(10), 0))
        field = tk.Frame(row, bg=T.BORDER)
        field.pack(side="left", fill="x", expand=True)
        self.entry = tk.Entry(field, bg=T.FIELD, fg=T.TEXT, font=self.f_entry,
                              insertbackground=T.ACCENT, relief="flat",
                              highlightthickness=0)
        self.entry.pack(fill="x", padx=1, pady=1, ipady=W.px(7))
        self.entry.bind("<Return>", lambda _e: self.add_movie())
        self.entry.focus_set()

        self.add_btn = W.RoundButton(row, "Добавить", self.add_movie,
                                     color=T.GREEN, fg="#0d2417", height=46,
                                     radius=14, bg=T.PANEL, font_px=13)
        self.add_btn.pack(side="left", padx=(W.px(8), 0))

        wrap = tk.Frame(inner, bg=T.BORDER)
        wrap.pack(fill="both", expand=True, pady=W.px(12))
        self.listbox = tk.Listbox(wrap, font=self.f_list, bg=T.FIELD, fg=T.TEXT,
                                  selectbackground=T.FIELD_HL,
                                  selectforeground="#ffffff", relief="flat",
                                  highlightthickness=0, activestyle="none",
                                  bd=0, width=26, height=13,
                                  selectborderwidth=0)
        self.listbox.pack(side="left", fill="both", expand=True, padx=1, pady=1)
        self.listbox.bind("<Double-Button-1>", lambda _e: self.remove_selected())
        scroll = ttk.Scrollbar(wrap, orient="vertical", style="Wheel.Vertical.TScrollbar",
                               command=self.listbox.yview)
        scroll.pack(side="right", fill="y", padx=(1, 1), pady=1)
        self.listbox.config(yscrollcommand=scroll.set)

        self.count = tk.Label(inner, text="Фильмов: 0", bg=T.PANEL, fg=T.MUTED,
                              font=self.f_small)
        self.count.pack(anchor="w")

        self.spin_btn = W.RoundButton(inner, "КРУТИТЬ", self.spin, color=T.ORANGE,
                                      fg="#1b1206", font_px=18, height=56,
                                      radius=17, bg=T.PANEL, width=240)
        self.spin_btn.pack(fill="x", pady=(W.px(12), W.px(8)))

        row2 = tk.Frame(inner, bg=T.PANEL)
        row2.pack(fill="x")
        self.del_btn = W.RoundButton(row2, "Удалить", self.remove_selected,
                                     color=T.RED, fg="#ffffff", font_px=12,
                                     height=42, radius=12, bg=T.PANEL,
                                     width=114)
        self.del_btn.pack(side="left")
        self.reset_btn = W.RoundButton(row2, "Сбросить", self.reset_all,
                                       color=T.SLATE, fg="#ffffff", font_px=12,
                                       height=42, radius=12, bg=T.PANEL,
                                       width=118)
        self.reset_btn.pack(side="left", padx=(W.px(8), 0))

        self.root.bind("<space>", self._on_space)
        self.root.bind("<Return>", self._on_return)
        self.root.bind("<Delete>", self._on_delete)
        self.root.bind("<Escape>", lambda _e: self._skip())

    def _build_layers(self) -> None:
        n = self.canvas_px
        # Непрозрачная подложка: фон окна + мягкая тень под колесом.
        # Непрозрачность важна: Tk вставляет такие картинки в разы быстрее,
        # чем изображения с полупрозрачными пикселями.
        self._base = Image.new("RGBA", (n, n), G.rgba(T.BG))
        self._base.alpha_composite(G.build_shadow(n, self.r_rim, self.scale))
        self._frame = self._base.copy()
        self._photo = ImageTk.PhotoImage(self._frame)
        self.canvas.create_image(0, 0, anchor="nw", image=self._photo)

        pw, ph = W.px(62 * self.k), W.px(92 * self.k)
        base = G.build_pointer(pw, ph)
        self._ptr_frames = []
        for k in range(-10, 11):
            angle = T.TICK_MAX_DEG * k / 10.0
            img = base.rotate(angle, resample=G.RES.BICUBIC,
                              center=(pw / 2, 0)) if angle else base
            self._ptr_frames.append(img)
        tip_r = T.R_SECTOR * 0.84 * self.scale * self.k
        self._ptr_xy = (int(n / 2 - pw / 2),
                        int(n / 2 - tip_r - (ph - 7 * self.scale * self.k)))

    # ───────────────────────────────────────────────────────────── данные
    def add_movie(self) -> None:
        if self.mode != "idle":
            return
        name = self.entry.get().strip()
        if not name:
            return
        if name in self.movies:
            self._set_status(f"«{name}» уже в списке", T.RED)
            return
        self.movies.append(name)
        self.hues.append(T.movie_hue(self._hue_seq))
        self._hue_seq += 1
        self.entry.delete(0, "end")
        self.rotation = 0.0
        self._rebuild_wheel()
        self._refresh_list()
        self._set_status(f"Добавлено: {name}", T.GREEN)

    def remove_selected(self) -> None:
        if self.mode != "idle":
            return
        sel = self.listbox.curselection()
        if not sel:
            self._set_status("Сначала выберите строку в списке", T.MUTED)
            return
        index = sel[0]
        name = self.movies.pop(index)
        self.hues.pop(index)
        self.rotation = 0.0
        self._rebuild_wheel()
        self._refresh_list()
        self._set_status(f"Удалено: {name}", T.ORANGE)

    def reset_all(self) -> None:
        if self.mode != "idle" or not self.movies:
            return
        self.movies.clear()
        self.hues.clear()
        self.rotation = 0.0
        self._rebuild_wheel()
        self._refresh_list()
        self._set_status("Список очищен. Добавьте фильмы.", T.MUTED)

    def _refresh_list(self) -> None:
        self.listbox.delete(0, "end")
        for i, name in enumerate(self.movies):
            self.listbox.insert("end", name)
            self.listbox.itemconfig(i, foreground=T.row_color(self.hues[i]))
        self.count.config(text=f"Фильмов: {len(self.movies)}")
        idle = self.mode == "idle"
        self.add_btn.set_state("normal" if idle else "disabled")
        self.del_btn.set_state("normal" if idle else "disabled")
        self.reset_btn.set_state("normal" if idle else "disabled")
        self.spin_btn.set_state("normal" if (idle and len(self.movies) >= 2)
                                else "disabled")

    def _rebuild_wheel(self) -> None:
        key = tuple(self.movies)
        if key == self._master_key:
            return
        self._master_key = key
        if not self.movies:
            self._master = G.build_placeholder(self.r_sector, self.r_rim)
        else:
            entries = [(self.movies[i], T.sector_color(self.hues[i], i))
                       for i in range(len(self.movies))]
            self._master = G.build_wheel(entries, self.r_sector, self.r_rim)
        self._master_xy = ((self.canvas_px - self._master.width) // 2,
                           (self.canvas_px - self._master.height) // 2)
        self._rot_cache = None
        self.dirty = True

    def _set_status(self, text: str, color: str) -> None:
        self.status.config(text=text, fg=color)

    # ────────────────────────────────────────────────────────────── запуск
    def spin(self) -> None:
        if self.mode == "celebrate":
            self._finish()
            return
        if self.mode != "idle":
            return
        n = len(self.movies)
        if n < 2:
            self._set_status("★ Победитель: " + self.movies[0] if n == 1
                             else "Сначала добавьте фильмы", T.ACCENT)
            return

        index = random.randrange(n)
        self._winner_idx = index
        self._seg = 360.0 / n
        target = index * self._seg + self._seg / 2.0
        base = (90.0 - target) % 360.0
        k = math.ceil((self.rotation + T.SPIN_TURNS * 360.0 - base) / 360.0)
        self._rot_from = self.rotation
        self._rot_to = base + 360.0 * k
        self._spin_start = time.monotonic()
        self._last_cross = self._cross_index()
        self._tick_from = -1.0
        self.mode = "spin"
        self._refresh_list()
        self._set_status("Крутим…", T.ACCENT)

    def _cross_index(self) -> int:
        return int(((90.0 - self.rotation) % 360.0) / self._seg)

    # ──────────────────────────────────────────────────────── празднование
    def _on_spin_done(self) -> None:
        self.mode = "celebrate"
        self._celebrate_start = time.monotonic()
        self._pointer_rest()
        n = len(self.movies)
        # подсветка выпавшего сектора (строится один раз под нужным углом)
        seg = 360.0 / n
        mid_abs = self._winner_idx * seg + seg / 2.0 + self.rotation
        self._glow = G.build_glow(self.canvas_px, seg, self.r_sector,
                                  angle=mid_abs)

        winner = self.movies[self._winner_idx]
        self._confetti = G.Confetti(self.canvas_px, self.canvas_px)
        left = n - 1
        subtitle = ("удалён из списка · остался последний"
                    if left == 1 else f"удалён из списка · осталось {left}")
        self._card_base = G.build_card(W.px(430), "В Ы П А Л   Ф И Л Ь М",
                                       winner, subtitle)
        self._card_view = None
        self._set_status(f"Выпало: {winner}", T.ACCENT)

    def _update_celebration(self, now: float) -> None:
        elapsed = now - self._celebrate_start
        if self._confetti is not None:
            self._confetti.update(self._dt)
        self._fade = min(1.0, max(0.0, (T.CELEBRATE_S - elapsed) / 0.5))

        base = self._card_base
        if base is not None:
            if elapsed < T.CARD_IN_S:
                k = ease_out_cubic(elapsed / T.CARD_IN_S)
                scale, alpha = 0.60 + 0.40 * k, 1.0
            elif elapsed < T.CELEBRATE_S - T.CARD_OUT_S:
                scale, alpha = 1.0, 1.0
            else:
                k = (elapsed - (T.CELEBRATE_S - T.CARD_OUT_S)) / T.CARD_OUT_S
                scale, alpha = 1.0, max(0.0, 1.0 - k)
            w = max(4, int(base.width * scale))
            h = max(4, int(base.height * scale))
            view = base.resize((w, h), G.RES.BILINEAR)
            if alpha < 1.0:
                view = view.copy()
                view.putalpha(view.getchannel("A").point(lambda v: int(v * alpha)))
            self._card_view = view
        if elapsed >= T.CELEBRATE_S:
            self._finish()

    def _finish(self) -> None:
        index = self._winner_idx
        winner = self.movies[index] if index is not None else None
        self.mode = "idle"
        self._confetti = None
        self._card_base = None
        self._card_view = None
        self._glow = None
        self._winner_idx = None
        self._pointer_rest()
        if index is not None and 0 <= index < len(self.movies):
            self.movies.pop(index)
            self.hues.pop(index)
        self.rotation = 0.0
        self._rebuild_wheel()
        self._refresh_list()
        if len(self.movies) == 1:
            self._set_status(f"★ Победитель: {self.movies[0]}", T.ACCENT)
        elif not self.movies:
            self._set_status("Крутить больше нечего", T.MUTED)
        else:
            self._set_status(
                f"Выпало и удалено: {winner} · осталось {len(self.movies)}",
                T.ACCENT)

    def _skip(self) -> None:
        if self.mode == "celebrate":
            self._finish()

    # ───────────────────────────────────────────────────────── указатель
    def _pointer_rest(self) -> None:
        self._tick_from = -1.0
        if self._ptr_idx != 10:
            self._ptr_idx = 10
            self.dirty = True

    def _pointer_update(self, now: float) -> None:
        t = now - self._tick_from
        if self._tick_from < 0 or t > 0.30:
            self._pointer_rest()
            return
        angle = (T.TICK_MAX_DEG * math.exp(-t / T.TICK_TAU)
                 * math.cos(math.tau * t / (T.TICK_TAU * 3.0)))
        idx = max(0, min(20, int(round(angle / T.TICK_MAX_DEG * 10)) + 10))
        if idx != self._ptr_idx:
            self._ptr_idx = idx
            self.dirty = True

    # ──────────────────────────────────────────────────────────── кадры
    def _loop(self) -> None:
        now = time.monotonic()
        self._dt = min(0.05, now - self._last_frame)
        self._last_frame = now

        if self.mode == "spin":
            t = min(1.0, (now - self._spin_start) / T.SPIN_SECONDS)
            self.rotation = (self._rot_from
                             + (self._rot_to - self._rot_from) * ease_out_cubic(t))
            cross = self._cross_index()
            if cross != self._last_cross:
                self._last_cross = cross
                self._tick_from = now
            self._pointer_update(now)
            if t >= 1.0:
                self.rotation %= 360.0
                self._on_spin_done()
            self._render()
        elif self.mode == "celebrate":
            self._update_celebration(now)
            self._render()
        elif self.dirty:
            self._render()
            self.dirty = False

        self.root.after(T.FRAME_MS, self._loop)

    def _render(self) -> None:
        frame = self._frame
        n = self.canvas_px
        frame.paste(self._base, (0, 0))

        if self._master is not None:
            if self.rotation:
                quality = G.RES.BILINEAR if self.mode == "spin" else G.RES.BICUBIC
                cached = self._rot_cache
                if (cached is not None and cached[0] == self.rotation
                        and cached[2] is quality):
                    rot = cached[1]
                else:
                    rot = self._master.rotate(self.rotation, resample=quality,
                                              expand=False)
                    self._rot_cache = (self.rotation, rot, quality)
            else:
                rot = self._master
            frame.alpha_composite(rot, self._master_xy)

        if self.mode == "celebrate":
            if self._glow is not None:
                frame.alpha_composite(self._glow)
            if self._confetti is not None:
                self._confetti.draw(frame, self._fade)
            view = self._card_view
            if view is not None:
                x = (n - view.width) // 2
                y = int(n * 0.61) - view.height // 2
                frame.alpha_composite(view, (x, y))

        frame.alpha_composite(self._ptr_frames[self._ptr_idx], self._ptr_xy)
        self._photo.paste(frame)

    # ───────────────────────────────────────────────────────── клавиши
    def _on_space(self, _event=None):
        if self.root.focus_get() is self.entry:
            return None
        self.spin()
        return "break"

    def _on_return(self, _event=None):
        if self.root.focus_get() is self.entry:
            return None
        self.spin()
        return "break"

    def _on_delete(self, _event=None):
        if self.root.focus_get() is self.entry:
            return None
        self.remove_selected()
        return "break"


def main() -> None:
    enable_dpi_awareness()
    root = tk.Tk()
    WheelApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
