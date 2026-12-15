# -*- coding: utf-8 -*-
"""Скруглённые кнопки на Canvas: Tk на Windows игнорирует цвет tk.Button,
поэтому плашки рисуются в Pillow и подставляются как картинки."""

from __future__ import annotations

import tkinter as tk

from PIL import ImageTk

import graphics as G
import theme as T

SCALE = 1.0            # задаёт приложение при старте


def px(value: float) -> int:
    """Логические пиксели -> физические с учётом масштаба экрана."""
    return max(1, int(round(value * SCALE)))


class RoundButton(tk.Canvas):
    """Кнопка со скруглением, градиентом, тенью и состояниями."""

    def __init__(self, master, text: str, command=None, *, color: str = T.ORANGE,
                 fg: str = "#1b1206", font_px: int = 14, height: int = 46,
                 radius: int = 14, bg: str = T.BG, state: str = "normal",
                 width: int | None = None):
        self._cfg = {
            "text": text, "color": color, "fg": fg, "font_px": font_px,
            "radius": radius, "height": height,
        }
        if width is None:
            probe = G.get_font(font_px * SCALE, bold=True)
            text_w = probe.getlength(text)
            width = int(text_w / SCALE + 44)
        width = max(width, 60)

        super().__init__(master, width=px(width), height=px(height), bg=bg,
                         highlightthickness=0, bd=0, takefocus=0)
        self._command = command
        self._state = state
        self._images: dict[str, ImageTk.PhotoImage] = {}
        self._bw, self._bh = px(width), px(height)
        self._item = self.create_image(self._bw / 2, self._bh / 2,
                                       image=self._image("normal"))
        self._sync_cursor()
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)

    # ------------------------------------------------------------- картинки
    def _image(self, state: str) -> ImageTk.PhotoImage:
        if state not in self._images:
            cfg = self._cfg
            img = G.build_button(cfg["text"], self._bw, self._bh,
                                 px(cfg["radius"]), cfg["color"], cfg["fg"],
                                 state, cfg["font_px"] * SCALE)
            self._images[state] = ImageTk.PhotoImage(img)
        return self._images[state]

    def _show(self, state: str) -> None:
        self.itemconfig(self._item, image=self._image(state))

    def _sync_cursor(self) -> None:
        self.configure(cursor="hand2" if self._state != "disabled" else "arrow")

    # -------------------------------------------------------------- события
    def _on_enter(self, _e=None):
        if self._state == "normal":
            self._show("hover")

    def _on_leave(self, _e=None):
        if self._state == "normal":
            self._show("normal")

    def _on_press(self, _e=None):
        if self._state == "normal":
            self._show("active")

    def _on_release(self, event=None):
        if self._state != "normal":
            return
        inside = (0 <= event.x < self._bw and 0 <= event.y < self._bh) \
            if event is not None else True
        self._show("hover" if inside else "normal")
        if inside and self._command is not None:
            self._command()

    # ----------------------------------------------------------------- API
    def set_state(self, state: str) -> None:
        if state == self._state:
            return
        self._state = state
        self._show(state)
        self._sync_cursor()

    def set_text(self, text: str) -> None:
        if text == self._cfg["text"]:
            return
        self._cfg["text"] = text
        self._images.clear()
        self._show(self._state)
