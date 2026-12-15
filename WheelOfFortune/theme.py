# -*- coding: utf-8 -*-
"""Палитра, геометрия и правила подбора цветов секторов.

Все размеры здесь заданы в логических пикселях (расчёт на 96 dpi).
Во время работы они домножаются на масштаб экрана (см. graphics/scaling).
"""

import colorsys

# ── Интерфейс ───────────────────────────────────────────────────────────────
BG        = "#101319"          # фон окна
PANEL     = "#181c25"          # правая панель
PANEL_2   = "#20242f"          # карточка победителя
FIELD     = "#252a36"          # поля ввода и список
FIELD_HL  = "#2f3544"          # выделение строки списка
BORDER    = "#2c3342"
TEXT      = "#eef1f7"
MUTED     = "#8d97a8"

ACCENT    = "#f5c451"          # золото (акцент)
ACCENT_DK = "#b98d1b"
GOLD_LT   = (255, 232, 150)    # светлое золото обода
GOLD_DK   = (138, 86, 20)      # тёмная бронза обода

GREEN,  GREEN_DK  = "#37d67a", "#1fa45f"
ORANGE, ORANGE_DK = "#ff8a3d", "#d9691f"
RED,    RED_DK    = "#ef5350", "#bf3b38"
SLATE,  SLATE_DK  = "#454e61", "#333b4b"

# ── Геометрия колеса (логические px) ───────────────────────────────────────
CANVAS   = 660.0               # сторона квадрата под колесо
CENTER   = CANVAS / 2.0
R_SECTOR = 250.0               # радиус секторов
R_RIM    = 268.0               # внешний радиус золотого обода
R_BULB   = 259.0               # радиус окружности лампочек
BULB_R   = 5.0
BULB_STEP = 46.0               # расстояние между лампочками
R_HUB    = 46.0                # ступица
R_TEXT   = 0.64                # где по радиусу центр подписи (доля R_SECTOR)
PAD      = 6                   # запас вокруг обода внутри картинки колеса

# ── Секторы ─────────────────────────────────────────────────────────────────
SECTOR_S        = 0.72         # насыщенность
SECTOR_L_EVEN   = 0.60         # светлота чётных (шахматный ритм)
SECTOR_L_ODD    = 0.49
GOLDEN_ANGLE    = 0.381966011  # приращение оттенка между фильмами
HUE_START       = 0.04

# ── Анимация ────────────────────────────────────────────────────────────────
FRAME_MS     = 16              # ~60 кадров/с
SPIN_SECONDS = 6.0
SPIN_TURNS   = 5               # минимум полных оборотов
TICK_MAX_DEG = 6.0             # максимальный "отскок" указателя
TICK_TAU     = 0.055           # затухание отскока, с
CELEBRATE_S  = 2.4             # длительность празднования, с
CARD_IN_S    = 0.45            # появление карточки, с
CARD_OUT_S   = 0.35            # исчезновение карточки, с

# ── Конфетти ────────────────────────────────────────────────────────────────
CONFETTI_COUNT = 140
CONFETTI_COLORS = [
    "#f5c451", "#ff8a3d", "#37d67a", "#4aa3ff", "#ef5350",
    "#c56bff", "#ffffff", "#ffe89a", "#5ce1e6",
]


def _hex(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v * 255))) for v in rgb)


def hue_to_hex(hue, light, sat=SECTOR_S):
    """HSL -> hex (hue и sat в диапазоне 0..1, light тоже)."""
    r, g, b = colorsys.hls_to_rgb(hue % 1.0, light, sat)
    return _hex((r, g, b))


def movie_hue(index):
    """Стабильный оттенок для N-го добавленного фильма (золотое сечение)."""
    return (HUE_START + index * GOLDEN_ANGLE) % 1.0


def row_color(hue):
    """Цвет строки списка — тот же оттенок, что у сектора."""
    return hue_to_hex(hue, 0.70)


def sector_color(hue, position):
    """Цвет сектора: оттенок закреплён за фильмом, светлота чередуется."""
    light = SECTOR_L_EVEN if position % 2 == 0 else SECTOR_L_ODD
    return hue_to_hex(hue, light)


def labels_max_width(n_segments):
    """Сколько пикселей по радиусу доступно подписи сектора."""
    seg_rad = 6.283185 / max(1, n_segments)
    return min(0.68 * R_SECTOR, 0.85 * seg_rad * R_SECTOR)


def label_px(n_segments, scale=1.0):
    """Размер шрифта подписи: вписываем ~6 знаков в дугу сектора."""
    seg_rad = 6.283185 / max(1, n_segments)
    by_arc = 0.55 * seg_rad * R_TEXT * R_SECTOR      # по высоте строки
    by_len = labels_max_width(n_segments) / 5.0      # по длине названия
    return max(8.0, min(0.105 * R_SECTOR, by_arc, by_len)) * scale
