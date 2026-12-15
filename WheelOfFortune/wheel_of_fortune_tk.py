# -*- coding: utf-8 -*-
"""
Колесо фортуны для выбора фильма.

Как работает:
  1. Добавляете названия фильмов в поле ввода.
  2. Нажимаете "Крутить".
  3. Колесо крутится, останавливается и показывает выбранный фильм.
  4. Выбранный фильм удаляется из списка, и так до тех пор,
     пока не останется последний фильм - он и объявляется победителем.

Запуск:  python wheel_of_fortune.py
"""

import math
import random
import time
import tkinter as tk
from tkinter import font as tkfont

# --- Геометрия колеса ---
CANVAS_SIZE = 620
CENTER = CANVAS_SIZE / 2
RADIUS = 250.0
POINTER_ANGLE = 90.0  # математический угол указателя (вверху колеса)

# --- Анимация ---
FRAME_MS = 16
SPIN_SECONDS = 4.2      # длительность вращения
SPIN_TURNS = 6          # минимальное число полных оборотов

# --- Палитра сегментов ---
PALETTE = [
    "#e74c3c", "#f39c12", "#f1c40f", "#2ecc71", "#1abc9c",
    "#3498db", "#9b59b6", "#e84393", "#e67e22", "#16a085",
    "#2980b9", "#8e44ad", "#d35400", "#27ae60", "#c0392b",
    "#00bcd4", "#ff7043", "#7cb342", "#5c6bc0", "#ec407a",
]


def ease_out_cubic(t: float) -> float:
    """Плавное замедление в конце вращения."""
    return 1.0 - (1.0 - t) ** 3


class WheelOfFortune:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.movies: list[str] = []
        self.rotation = 0.0          # текущий угол поворота колеса, градусы
        self._spinning = False
        self._anim = None            # id запланированного after(...)
        self._winner_index = None

        root.title("Колесо фортуны - выбор фильма")
        root.configure(bg="#1f2430")
        root.resizable(False, False)

        self._build_ui()
        self._redraw()

    # ------------------------------------------------------------------ UI
    def _build_ui(self) -> None:
        title_font = tkfont.Font(family="Segoe UI", size=16, weight="bold")
        ui_font = tkfont.Font(family="Segoe UI", size=11)
        small_font = tkfont.Font(family="Segoe UI", size=10)

        # Левая часть: колесо
        left = tk.Frame(self.root, bg="#1f2430")
        left.grid(row=0, column=0, padx=12, pady=12, sticky="n")

        tk.Label(left, text="Колесо фортуны", bg="#1f2430", fg="#f5f6fa",
                 font=title_font).pack(pady=(0, 6))

        self.canvas = tk.Canvas(left, width=CANVAS_SIZE, height=CANVAS_SIZE,
                                bg="#1f2430", highlightthickness=0)
        self.canvas.pack()

        self.status = tk.Label(left, text="Добавьте фильмы и нажмите «Крутить»",
                               bg="#1f2430", fg="#f1c40f", font=ui_font,
                               wraplength=CANVAS_SIZE, justify="center")
        self.status.pack(pady=(6, 0))

        # Правая часть: управление
        right = tk.Frame(self.root, bg="#262b38")
        right.grid(row=0, column=1, padx=(0, 12), pady=12, sticky="nsew")

        tk.Label(right, text="Список фильмов", bg="#262b38", fg="#f5f6fa",
                 font=title_font).pack(padx=14, pady=(14, 8), anchor="w")

        add_row = tk.Frame(right, bg="#262b38")
        add_row.pack(padx=14, fill="x")

        self.entry = tk.Entry(add_row, font=ui_font, bg="#343b4d", fg="#f5f6fa",
                              insertbackground="#f5f6fa", relief="flat")
        self.entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 6))
        self.entry.bind("<Return>", lambda _e: self.add_movie())
        self.entry.focus_set()

        self.add_btn = tk.Button(add_row, text="Добавить", command=self.add_movie,
                                 bg="#2ecc71", fg="#10231a", font=ui_font,
                                 relief="flat", padx=12, cursor="hand2",
                                 activebackground="#27ae60")
        self.add_btn.pack(side="left")

        list_frame = tk.Frame(right, bg="#262b38")
        list_frame.pack(padx=14, pady=10, fill="both", expand=True)

        self.listbox = tk.Listbox(list_frame, font=ui_font, bg="#343b4d",
                                  fg="#f5f6fa", selectbackground="#3498db",
                                  selectforeground="#ffffff", relief="flat",
                                  activestyle="none", width=30, height=18,
                                  highlightthickness=0)
        self.listbox.pack(side="left", fill="both", expand=True)
        scroll = tk.Scrollbar(list_frame, command=self.listbox.yview)
        scroll.pack(side="right", fill="y")
        self.listbox.config(yscrollcommand=scroll.set)

        buttons = tk.Frame(right, bg="#262b38")
        buttons.pack(padx=14, pady=(0, 14), fill="x")

        self.spin_btn = tk.Button(buttons, text="🎡  КРУТИТЬ", command=self.spin,
                                  bg="#e67e22", fg="#1b1206", font=title_font,
                                  relief="flat", pady=10, cursor="hand2",
                                  activebackground="#d35400")
        self.spin_btn.pack(fill="x", pady=(0, 8))

        row = tk.Frame(buttons, bg="#262b38")
        row.pack(fill="x")
        self.remove_btn = tk.Button(row, text="Удалить выбранный",
                                    command=self.remove_selected,
                                    bg="#c0392b", fg="#f5f6fa", font=small_font,
                                    relief="flat", pady=6, cursor="hand2",
                                    activebackground="#a93226")
        self.remove_btn.pack(side="left", fill="x", expand=True, padx=(0, 4))
        self.reset_btn = tk.Button(row, text="Сбросить всё", command=self.reset_all,
                                   bg="#4b5566", fg="#f5f6fa", font=small_font,
                                   relief="flat", pady=6, cursor="hand2",
                                   activebackground="#3b4453")
        self.reset_btn.pack(side="left", fill="x", expand=True, padx=(4, 0))

        self.count_label = tk.Label(right, text="Фильмов: 0", bg="#262b38",
                                    fg="#9aa4b2", font=small_font)
        self.count_label.pack(padx=14, pady=(0, 12), anchor="w")

    # --------------------------------------------------------------- данные
    def add_movie(self) -> None:
        if self._spinning:
            return
        name = self.entry.get().strip()
        if not name:
            return
        if name in self.movies:
            self.status.config(text=f"«{name}» уже в списке", fg="#e74c3c")
            return
        self.movies.append(name)
        self.entry.delete(0, "end")
        self.rotation = 0.0
        self._winner_index = None
        self._refresh()
        self.status.config(text=f"Добавлено: {name}", fg="#2ecc71")

    def remove_selected(self) -> None:
        if self._spinning:
            return
        sel = self.listbox.curselection()
        if not sel:
            return
        name = self.movies.pop(sel[0])
        self.rotation = 0.0
        self._winner_index = None
        self._refresh()
        self.status.config(text=f"Удалено: {name}", fg="#e67e22")

    def reset_all(self) -> None:
        if self._spinning:
            return
        if self._cancel_anim():
            return
        self.movies.clear()
        self.rotation = 0.0
        self._winner_index = None
        self._refresh()
        self.status.config(text="Список очищен. Добавьте фильмы.", fg="#f1c40f")

    def _cancel_anim(self) -> bool:
        if self._anim is not None:
            self.root.after_cancel(self._anim)
            self._anim = None
            self._spinning = False
            return True
        return False

    def _refresh(self) -> None:
        self.listbox.delete(0, "end")
        for name in self.movies:
            self.listbox.insert("end", name)
        self.count_label.config(text=f"Фильмов: {len(self.movies)}")
        self._update_buttons()
        self._redraw()

    def _update_buttons(self) -> None:
        n = len(self.movies)
        if n < 2:
            self.spin_btn.config(state="disabled", bg="#5a4a33")
        else:
            self.spin_btn.config(state="normal", bg="#e67e22")
        state = "normal" if not self._spinning else "disabled"
        self.add_btn.config(state=state)
        self.remove_btn.config(state=state)
        self.reset_btn.config(state=state)

    # ------------------------------------------------------------- вращение
    def spin(self) -> None:
        if self._spinning:
            return
        n = len(self.movies)
        if n < 2:
            if n == 1:
                self.status.config(
                    text=f"🏆 Победитель: {self.movies[0]}", fg="#f1c40f")
            else:
                self.status.config(text="Сначала добавьте фильмы", fg="#e74c3c")
            return

        self._spinning = True
        self._winner_index = None
        self._update_buttons()
        self.status.config(text="Крутим...", fg="#f1c40f")

        index = random.randrange(n)
        self._winner_index = index

        seg = 360.0 / n
        target_local = index * seg + seg / 2.0
        base = (POINTER_ANGLE - target_local) % 360.0

        # ближайший угол, который больше текущего и даёт нужные обороты
        min_rotation = self.rotation + SPIN_TURNS * 360.0
        k = math.ceil((min_rotation - base) / 360.0)
        final_rotation = base + 360.0 * k

        start_rotation = self.rotation
        total = final_rotation - start_rotation
        start_time = time.monotonic()

        def step() -> None:
            elapsed = time.monotonic() - start_time
            t = min(1.0, elapsed / SPIN_SECONDS)
            self.rotation = start_rotation + total * ease_out_cubic(t)
            self._redraw()
            if t < 1.0:
                self._anim = self.root.after(FRAME_MS, step)
            else:
                self.rotation = final_rotation % 360.0
                self._anim = None
                self._spinning = False
                self._finish_spin(index)

        step()

    def _finish_spin(self, index: int) -> None:
        winner = self.movies[index]
        self.movies.pop(index)
        self.rotation = 0.0
        self._winner_index = None
        self._refresh()

        if len(self.movies) == 1:
            self.status.config(
                text=f"🎬 Выпало: {winner}  →  остался последний: "
                     f"🏆 {self.movies[0]}", fg="#f1c40f")
        elif not self.movies:
            self.status.config(text=f"🎬 Выпало: {winner}", fg="#f1c40f")
        else:
            self.status.config(
                text=f"🎬 Выпало и удалено: {winner}  "
                     f"(осталось {len(self.movies)})", fg="#f1c40f")

    # ------------------------------------------------------------ отрисовка
    def _redraw(self) -> None:
        c = self.canvas
        c.delete("all")

        n = len(self.movies)

        # тень колеса
        c.create_oval(CENTER - RADIUS - 8, CENTER - RADIUS - 8,
                      CENTER + RADIUS + 8, CENTER + RADIUS + 8,
                      fill="#171b24", outline="")

        if n == 0:
            c.create_oval(CENTER - RADIUS, CENTER - RADIUS,
                          CENTER + RADIUS, CENTER + RADIUS,
                          fill="#343b4d", outline="#4b5566", width=3)
            c.create_text(CENTER, CENTER, text="Добавьте фильмы\nсправа ➜",
                          fill="#9aa4b2", font=("Segoe UI", 20), justify="center")
            self._draw_pointer()
            return

        seg = 360.0 / n
        box = (CENTER - RADIUS, CENTER - RADIUS, CENTER + RADIUS, CENTER + RADIUS)

        for i in range(n):
            start = i * seg + self.rotation
            c.create_arc(*box, start=start, extent=seg,
                         fill=PALETTE[i % len(PALETTE)],
                         outline="#171b24", width=2, style="pieslice")

        # подписи
        max_len = 18 if n <= 12 else (12 if n <= 20 else 9)
        size = 13 if n <= 8 else (11 if n <= 16 else 9)
        for i in range(n):
            mid = i * seg + seg / 2.0 + self.rotation
            rad = math.radians(mid)
            tx = CENTER + math.cos(rad) * RADIUS * 0.66
            ty = CENTER - math.sin(rad) * RADIUS * 0.66
            text = self.movies[i]
            if len(text) > max_len:
                text = text[: max_len - 1] + "…"
            a = mid % 360.0
            if 90.0 < a < 270.0:      # держим текст "не вверх ногами"
                a += 180.0
            c.create_text(tx, ty, text=text, angle=a, fill="#1b1b1b",
                          font=("Segoe UI", size, "bold"))

        # ступица
        c.create_oval(CENTER - 26, CENTER - 26, CENTER + 26, CENTER + 26,
                      fill="#1f2430", outline="#f1c40f", width=3)
        c.create_text(CENTER, CENTER, text="🎬", font=("Segoe UI", 20))

        self._draw_pointer()

    def _draw_pointer(self) -> None:
        top = CENTER - RADIUS - 6
        self.canvas.create_polygon(
            CENTER - 22, top - 26,
            CENTER + 22, top - 26,
            CENTER, top + 26,
            fill="#f1c40f", outline="#b7950b", width=2)


def main() -> None:
    root = tk.Tk()
    WheelOfFortune(root)
    root.mainloop()


if __name__ == "__main__":
    main()
