# -*- coding: utf-8 -*-
"""Отрисовка графики через Pillow: сглаживание, градиенты, тени, конфетти.

Всё, что видит пользователь, рисуется здесь. Каждый статичный слой строится
один раз в увеличенном масштабе (суперсэмплинг) и уменьшается фильтром
LANCZOS — именно так в Tk-приложении получается сглаживание.
"""

from __future__ import annotations

import math
import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

import theme as T

RES = Image.Resampling
SS = 3                      # суперсэмплинг колеса
SS_SMALL = 2                # суперсэмплинг карточки, кнопок, указателя
RAMP_PX = 512               # разрешение для радиальных градиентов

WIN_FONTS = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
_FONT_REG = ("segoeui.ttf", "arial.ttf", "tahoma.ttf", "DejaVuSans.ttf")
_FONT_BLD = ("segoeuib.ttf", "seguisb.ttf", "arialbd.ttf", "tahomabd.ttf",
             "DejaVuSans-Bold.ttf")
_fonts: dict[tuple[int, bool], ImageFont.FreeTypeFont] = {}
_CACHE: dict[tuple, Image.Image] = {}   # кэш статических слоёв колеса


# ─────────────────────────────────────────────────────────── цвета и шрифты
def get_font(size: float, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Шрифт Segoe UI нужного кегля с запасными вариантами."""
    key = (max(1, int(round(size))), bool(bold))
    if key not in _fonts:
        found = None
        for name in (_FONT_BLD if bold else _FONT_REG):
            for cand in (os.path.join(WIN_FONTS, name), name):
                try:
                    found = ImageFont.truetype(cand, key[0])
                    break
                except OSError:
                    continue
            if found is not None:
                break
        if found is None:
            try:
                found = ImageFont.load_default(key[0])
            except TypeError:
                found = ImageFont.load_default()
        _fonts[key] = found
    return _fonts[key]


def _rgb(color) -> tuple[int, int, int]:
    if isinstance(color, str):
        c = color.lstrip("#")
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(int(v) for v in color[:3])


def rgba(color, alpha: int = 255) -> tuple[int, int, int, int]:
    return _rgb(color) + (int(max(0, min(255, alpha))),)


def mix(c1, c2, t: float):
    a, b = _rgb(c1), _rgb(c2)
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def lighten(color, t: float):
    return mix(color, (255, 255, 255), t)


def darken(color, t: float):
    return mix(color, (0, 0, 0), t)


# ──────────────────────────────────────────────────────────────── градиенты
def _ramp_value(points, r: float) -> float:
    if r <= points[0][0]:
        return points[0][1]
    if r >= points[-1][0]:
        return points[-1][1]
    for (r0, v0), (r1, v1) in zip(points, points[1:]):
        if r0 <= r <= r1:
            t = 0.0 if r1 == r0 else (r - r0) / (r1 - r0)
            return v0 + (v1 - v0) * t
    return points[-1][1]


def _radial_ramp(px: int, points) -> Image.Image:
    """Радиальный профиль яркости: 0 в центре, 1 на краю."""
    img = Image.new("L", (px, px), 0)
    draw = ImageDraw.Draw(img)
    half = px / 2.0
    for i in range(px, -1, -1):
        value = _ramp_value(points, i / px)
        draw.ellipse([half - i, half - i, half + i, half + i],
                     fill=int(max(0, min(255, value))))
    return img


def _circle_mask(size: int, cx: float, cy: float, r: float, value: int = 255):
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=value)
    return mask


def radial_layer(size: int, points, color, r_norm: float = 1.0,
                 clip: Image.Image | None = None) -> Image.Image:
    """Полупрозрачный слой радиального затухания.

    points — пары (доля радиуса 0..1 в единицах r_norm, непрозрачность 0..255).
    """
    scaled = [(r * r_norm, v) for r, v in points]
    mask = _radial_ramp(RAMP_PX, scaled)
    if clip is not None:
        mask = ImageChops.multiply(
            mask, clip.resize((RAMP_PX, RAMP_PX), RES.BILINEAR))
    layer = Image.new("RGBA", (RAMP_PX, RAMP_PX), rgba(color, 0))
    layer.putalpha(mask)
    return layer.resize((size, size), RES.BILINEAR)


def _linear_layer(size: tuple[int, int], color_top, color_bottom):
    """Вертикальный градиент между двумя цветами (RGB-изображение)."""
    grad = Image.linear_gradient("L").resize(size, RES.BILINEAR)
    return ImageOps.colorize(grad, black=_rgb(color_top),
                             white=_rgb(color_bottom)).convert("RGBA")


# ─────────────────────────────────────────────────────────────────── колесо
def _rim_layer(size: int, c: float, r_sector: float, r_rim: float):
    """Золотой обод с металлическим градиентом."""
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse([c - r_rim, c - r_rim, c + r_rim, c + r_rim], fill=255)
    draw.ellipse([c - r_sector, c - r_sector, c + r_sector, c + r_sector],
                 fill=0)
    rim = _linear_layer((size, size), T.GOLD_LT, T.GOLD_DK)
    rim.putalpha(mask)
    return rim


def _bulbs_layer(size: int, c: float, r_bulb: float, bulb_r: float,
                 count: int):
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for k in range(count):
        angle = math.radians(k * 360.0 / count + 180.0 / count)
        bx = c + math.cos(angle) * r_bulb
        by = c - math.sin(angle) * r_bulb
        draw.ellipse([bx - bulb_r, by - bulb_r, bx + bulb_r, by + bulb_r],
                     fill=(104, 68, 16, 255))
        k2 = bulb_r * 0.74
        draw.ellipse([bx - k2, by - k2, bx + k2, by + k2],
                     fill=(255, 240, 190, 255))
        draw.ellipse([bx - bulb_r * 0.30, by - bulb_r * 0.48,
                      bx + bulb_r * 0.18, by + bulb_r * 0.02],
                     fill=(255, 255, 255, 215))
    return layer


def _hub_layer(size: int, c: float, r_hub: float) -> Image.Image:
    """Ступица: золотая шайба со звездой."""
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.ellipse([c - r_hub, c - r_hub, c + r_hub, c + r_hub],
                 fill=(52, 38, 14, 255))

    face = Image.new("L", (size, size), 0)
    ImageDraw.Draw(face).ellipse(
        [c - r_hub * 0.94, c - r_hub * 0.94, c + r_hub * 0.94, c + r_hub * 0.94],
        fill=255)
    gold = _linear_layer((size, size), T.GOLD_LT, T.GOLD_DK)
    gold.putalpha(face)
    layer.alpha_composite(gold)

    # блик сверху
    gloss = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    box = [c - r_hub * 0.88, c - r_hub * 0.88, c + r_hub * 0.88, c + r_hub * 0.88]
    ImageDraw.Draw(gloss).pieslice(box, start=180, end=340,
                                   fill=(255, 255, 255, 78))
    where = Image.new("L", (size, size), 0)
    ImageDraw.Draw(where).ellipse(box, fill=255)
    gloss.putalpha(ImageChops.multiply(gloss.getchannel("A"),
                                       where.point(lambda v: int(v * 0.55))))
    layer.alpha_composite(gloss.filter(ImageFilter.GaussianBlur(r_hub * 0.05)))

    # звезда
    star = []
    for i in range(10):
        radius = r_hub * 0.52 if i % 2 == 0 else r_hub * 0.22
        a = math.radians(90 + i * 36)
        star.append((c + math.cos(a) * radius, c - math.sin(a) * radius))
    ImageDraw.Draw(layer).polygon(star, fill=(126, 84, 18, 255),
                                  outline=(92, 60, 12, 255))
    ImageDraw.Draw(layer).ellipse(
        [c - r_hub, c - r_hub, c + r_hub, c + r_hub],
        outline=(70, 48, 12, 190), width=max(1, int(size * 0.0022)))
    return layer


def _fit_text(draw, text: str, font, max_width: float) -> str:
    if draw.textlength(text, font=font) <= max_width:
        return text
    cut = text
    while cut and draw.textlength(cut + "…", font=font) > max_width:
        cut = cut[:-1]
    return (cut + "…") if cut else "…"


def _labels_layer(size: int, c: float, r_sector: float, entries, text_px: float,
                  n: int) -> Image.Image:
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    seg = 360.0 / n
    probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    max_w = T.labels_max_width(n) * (r_sector / T.R_SECTOR)
    font = get_font(text_px, bold=True)

    # если длинное название не влезает — сначала пробуем уменьшить шрифт
    longest = max((str(label) for label, _color in entries),
                  key=lambda s: probe.textlength(s, font=font))
    if probe.textlength(longest, font=font) > max_w:
        for factor in (0.85, 0.72, 0.62, 0.54):
            smaller = get_font(text_px * factor, bold=True)
            if probe.textlength(longest, font=smaller) <= max_w:
                font = smaller
                text_px *= factor
                break

    reach = r_sector * T.R_TEXT

    for i, (label, _color) in enumerate(entries):
        mid = i * seg + seg / 2.0
        text = _fit_text(probe, str(label), font, max_w)
        tw = int(probe.textlength(text, font=font) + text_px * 3)
        th = int(text_px * 2.6)
        tile = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text(
            (tw / 2, th / 2), text, font=font, anchor="mm",
            fill=(20, 24, 32, 255),
            stroke_width=max(1, int(text_px * 0.10)),
            stroke_fill=(255, 255, 255, 120))
        angle = mid
        if 90.0 <= angle % 360.0 <= 270.0:
            angle += 180.0            # подпись не должна быть вверх ногами
        tile = tile.rotate(angle, resample=RES.BICUBIC, expand=True)
        px = c + math.cos(math.radians(mid)) * reach
        py = c - math.sin(math.radians(mid)) * reach
        layer.alpha_composite(tile, (int(px - tile.width / 2),
                                     int(py - tile.height / 2)))
    return layer


def _cached(key, factory):
    """Статические слои колеса зависят только от размера — держим их в кэше."""
    img = _CACHE.get(key)
    if img is None:
        if len(_CACHE) > 6:
            _CACHE.clear()
        img = factory()
        _CACHE[key] = img
    return img


def _downscale(img: Image.Image, size: int, step: int = SS) -> Image.Image:
    """Уменьшение с суперсэмплингом: ровный целочисленный шаг — box-фильтр."""
    if step > 1 and img.width % step == 0 and img.width // step == size:
        return img.reduce(step)
    return img.resize((size, size), RES.LANCZOS)


def _shade_layer(size: int, r_sector: float, rn: float, clip: Image.Image):
    """Объём секторов: затемнение к центру + блик у обода (кэшируется)."""
    def make():
        layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        layer.alpha_composite(
            radial_layer(size, [(0.0, 118), (0.55, 0), (1.0, 0)],
                         (6, 8, 14), rn, clip))
        layer.alpha_composite(
            radial_layer(size, [(0.0, 0), (0.60, 0), (0.88, 38), (1.0, 74)],
                         (255, 255, 255), rn, clip))
        return layer
    return _cached(("shade", size, round(rn, 4)), make)


def _over_layer(size: int, c: float, r_sector: float, r_rim: float,
                bulb_r: float, bulb_count: int):
    """Обод, лампочки и ступица — всё, что рисуется поверх секторов."""
    def make():
        layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        layer.alpha_composite(_rim_layer(size, c, r_sector, r_rim))
        draw = ImageDraw.Draw(layer)
        draw.ellipse([c - r_rim, c - r_rim, c + r_rim, c + r_rim],
                     outline=(58, 38, 8, 210), width=max(1, int(size * 0.0024)))
        draw.ellipse([c - r_sector, c - r_sector, c + r_sector, c + r_sector],
                     outline=(66, 44, 10, 170), width=max(1, int(size * 0.0018)))
        layer.alpha_composite(
            _bulbs_layer(size, c, (r_sector + r_rim) / 2.0, bulb_r, bulb_count))
        layer.alpha_composite(
            _hub_layer(size, c, r_sector * (T.R_HUB / T.R_SECTOR)))
        return layer
    return _cached(("over", size, round(r_sector, 1), round(r_rim, 1),
                    round(bulb_r, 2), bulb_count), make)


def _bulb_count(r_rim: float) -> int:
    return max(12, int(round(2 * math.pi * r_rim / (T.BULB_STEP * SS))))


def build_wheel(entries, r_sector: float, r_rim: float) -> Image.Image:
    """Секторы + подписи + обод + ступица одним изображением.

    entries — список пар (подпись, цвет). Картинка затем вращается целиком.
    """
    n = len(entries)
    size = int(math.ceil(2 * r_rim)) + 2 * T.PAD
    big = size * SS
    c = big / 2.0
    rs, rr = r_sector * SS, r_rim * SS
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # секторы
    seg = 360.0 / n
    box = [c - rs, c - rs, c + rs, c + rs]
    for i, (_label, color) in enumerate(entries):
        a0 = i * seg
        # PIL отсчитывает углы по часовой стрелке, у нас — против
        draw.pieslice(box, start=-(a0 + seg), end=-a0, fill=rgba(color))

    # разделители (при одном секторе их нет)
    lw = max(1, int(big * 0.0016))
    for i in range(n if n > 1 else 0):
        a = math.radians(i * seg)
        draw.line([(c, c), (c + math.cos(a) * rs, c - math.sin(a) * rs)],
                  fill=(0, 0, 0, 62), width=lw)

    # объём, подписи, обод со ступицей
    clip = _cached(("clip", big, round(rs, 1)),
                   lambda: _circle_mask(big, c, c, rs))
    img.alpha_composite(_shade_layer(big, rs, rs / (big / 2.0), clip))
    img.alpha_composite(_labels_layer(
        big, c, rs, entries,
        T.label_px(n) * (r_sector / T.R_SECTOR) * SS, n))
    img.alpha_composite(_over_layer(big, c, rs, rr, T.BULB_R * SS,
                                    _bulb_count(rr)))

    return _downscale(img, size)


def build_placeholder(r_sector: float, r_rim: float) -> Image.Image:
    """Пустое колесо: обод, пунктирное кольцо и подсказка."""
    size = int(math.ceil(2 * r_rim)) + 2 * T.PAD
    big = size * SS
    c = big / 2.0
    rs, rr = r_sector * SS, r_rim * SS
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.ellipse([c - rs, c - rs, c + rs, c + rs], fill=(30, 34, 44, 255))
    clip = _cached(("clip", big, round(rs, 1)),
                   lambda: _circle_mask(big, c, c, rs))
    img.alpha_composite(
        radial_layer(big, [(0.0, 150), (0.75, 20), (1.0, 0)], (8, 10, 16),
                     rs / (big / 2.0), clip))

    ring = [c - rs * 0.80, c - rs * 0.80, c + rs * 0.80, c + rs * 0.80]
    for a in range(0, 360, 14):
        draw.arc(ring, start=a, end=a + 7, fill=(88, 98, 118, 255),
                 width=max(1, int(big * 0.0035)))

    img.alpha_composite(_over_layer(big, c, rs, rr, T.BULB_R * SS,
                                    _bulb_count(rr)))

    font = get_font(0.088 * rs, bold=True)
    draw.text((c, c + rs * 0.44), "Добавьте фильмы", font=font,
              anchor="mm", fill=(150, 160, 178, 255))
    font2 = get_font(0.055 * rs)
    draw.text((c, c + rs * 0.58), "и нажмите «Крутить»", font=font2,
              anchor="mm", fill=(110, 120, 138, 255))

    return _downscale(img, size)


def build_shadow(canvas: int, r_rim: float, scale: float = 1.0) -> Image.Image:
    """Мягкая тень под колесом (статичный слой)."""
    blur = 18.0 * scale
    offset = 13.0 * scale
    img = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    c = canvas / 2.0
    r = r_rim * 0.97
    ImageDraw.Draw(img).ellipse(
        [c - r, c - r + offset, c + r, c + r + offset], fill=(0, 0, 0, 165))
    return img.filter(ImageFilter.GaussianBlur(blur))


def build_pointer(w: int, h: int) -> Image.Image:
    """Указатель-флажок: закруглённый треугольник с золотой заливкой."""
    s = SS_SMALL
    W, H = w * s, h * s
    top = 5 * s
    tip = H - 7 * s
    left, right = 6 * s, W - 6 * s
    path = [(left, top), (W / 2, tip), (right, top)]

    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.line(path + [path[0]], fill=255, width=int(12 * s), joint="curve")
    md.polygon(path, fill=255)

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 150))
    shadow.putalpha(mask.filter(ImageFilter.GaussianBlur(4 * s))
                    .point(lambda v: int(v * 0.5)))
    img.alpha_composite(shadow, (int(2 * s), int(4 * s)))

    face = _linear_layer((W, H), T.GOLD_LT, T.GOLD_DK)
    face.putalpha(mask)
    img.alpha_composite(face)

    inner = ImageDraw.Draw(img)
    inner.line(path + [path[0]], fill=(96, 62, 14, 220),
               width=max(1, int(1.6 * s)), joint="curve")
    return img.resize((w, h), RES.LANCZOS)


def build_glow(canvas: int, seg_deg: float, r_sector: float,
               color=T.ACCENT, angle: float = 90.0) -> Image.Image:
    """Мягкая подсветка сектора, сразу под нужным углом (в градусах math)."""
    c = canvas / 2.0
    img = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    box = [c - r_sector, c - r_sector, c + r_sector, c + r_sector]
    a0 = angle - seg_deg / 2.0
    a1 = angle + seg_deg / 2.0
    draw = ImageDraw.Draw(img)
    draw.pieslice(box, start=-a1, end=-a0, fill=rgba(color, 64))
    draw.pieslice(box, start=-a1, end=-a0, outline=(255, 255, 255, 225),
                  width=max(2, int(canvas * 0.006)))
    return img.filter(ImageFilter.GaussianBlur(canvas * 0.006))


def wrap_text(draw, text: str, font, max_width: float, max_lines: int = 2):
    """Переносит текст по словам, длинные слова укорачивает."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        if draw.textlength(word, font=font) > max_width:
            word = _fit_text(draw, word, font, max_width)
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
        if len(lines) == max_lines:
            break
    if current and len(lines) < max_lines:
        lines.append(current)
    if not lines:
        lines = ["…"]
    if len(lines) == max_lines:
        joined = " ".join(lines)
        if len(joined.split()) < len(words):
            lines[-1] = _fit_text(draw, lines[-1], font, max_width)
    return lines


def build_card(width: int, title: str, name: str, subtitle: str,
               accent=T.ACCENT) -> Image.Image:
    """Карточка результата: заголовок, название фильма, подпись."""
    s = SS_SMALL
    pad = 26
    title_px, name_px, sub_px = 12, 27, 12
    line_h = 34
    f_title = get_font(title_px * s, bold=True)
    f_name = get_font(name_px * s, bold=True)
    f_sub = get_font(sub_px * s)

    W = width * s
    probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    lines = wrap_text(probe, name, f_name, (width - 2 * pad) * s, max_lines=2)

    body_h = pad * 2 + 16 + 10 + line_h * len(lines) + 12 + 16
    HB = int(body_h * s)
    HM = int(10 * s)
    img = Image.new("RGBA", (W, HB + HM), (0, 0, 0, 0))

    shadow = Image.new("RGBA", (W, HB + HM), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [5 * s, 8 * s, W - 5 * s, HB + 1 * s], radius=22 * s, fill=(0, 0, 0, 165))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(8 * s)))

    mask = Image.new("L", (W, HB + HM), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, HB - 1],
                                           radius=22 * s, fill=255)
    face = Image.new("RGBA", (W, HB + HM), rgba(T.PANEL_2, 253))
    face.putalpha(mask)
    img.alpha_composite(face)

    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([0, 0, W - 1, HB - 1], radius=22 * s,
                           outline=rgba(accent, 210), width=max(1, int(1.6 * s)))
    draw.rounded_rectangle([2 * s, 2 * s, W - 3 * s, HB - 3 * s], radius=20 * s,
                           outline=(255, 255, 255, 24), width=max(1, s))

    y = pad * s
    draw.text((W / 2, y + 8 * s), title, font=f_title, anchor="mm",
              fill=rgba(accent))
    y += 26 * s
    for line in lines:
        draw.text((W / 2, y + line_h * s / 2), line, font=f_name, anchor="mm",
                  fill=rgba(T.TEXT))
        y += line_h * s
    y += 12 * s
    draw.text((W / 2, y + 8 * s), subtitle, font=f_sub, anchor="mm",
              fill=rgba(T.MUTED))
    return img.resize((width, body_h + 10), RES.LANCZOS)


def build_button(text: str, w: int, h: int, radius: int, color, fg,
                 state: str = "normal", font_px: int = 14) -> Image.Image:
    """Плашка кнопки: скругление, вертикальный градиент, тень."""
    s = SS_SMALL
    W, H = w * s, h * s
    off = 3 * s
    body = H - off
    press = state == "active"
    if state == "hover":
        color = lighten(color, 0.12)
    elif press:
        color = darken(color, 0.12)
    elif state == "disabled":
        color = mix(color, (58, 62, 74), 0.62)
    shift = int(1 * s) if press else 0

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [2 * s, off, W - 2 * s, body + off], radius=radius * s,
        fill=(0, 0, 0, 80 if press else 130))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(2.5 * s)))

    grad = Image.linear_gradient("L").resize((W, body), RES.BILINEAR)
    face = ImageOps.colorize(grad, black=lighten(color, 0.20),
                             white=darken(color, 0.20)).convert("RGBA")
    fmask = Image.new("L", (W, body), 0)
    ImageDraw.Draw(fmask).rounded_rectangle([0, 0, W - 1, body - 1],
                                            radius=radius * s, fill=255)
    face.putalpha(fmask)
    if state == "disabled":
        face = Image.alpha_composite(
            face, Image.new("RGBA", (W, body), (18, 20, 26, 130)))
    img.alpha_composite(face, (0, shift))

    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([0, shift, W - 1, body - 1 + shift],
                           radius=radius * s, outline=(0, 0, 0, 46),
                           width=max(1, int(0.9 * s)))
    draw.line([(radius * s * 0.8, 1.6 * s + shift),
               (W - radius * s * 0.8, 1.6 * s + shift)],
              fill=(255, 255, 255, 64), width=max(1, s))
    font = get_font(font_px * s, bold=True)
    draw.text((W / 2, body / 2 + shift), text, font=font, anchor="mm",
              fill=rgba(T.MUTED if state == "disabled" else fg))
    return img.resize((w, h), RES.LANCZOS)


def build_icon(px: int = 64) -> Image.Image:
    """Иконка приложения — мини-колесо."""
    s = 4
    size = px * s
    c = size / 2.0
    rr = c - s
    rs = rr * 0.86
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    box = [c - rs, c - rs, c + rs, c + rs]
    for i in range(6):
        draw.pieslice(box, start=-(i * 60 + 60), end=-(i * 60),
                      fill=rgba(T.sector_color(T.movie_hue(i), i)))
    img.alpha_composite(_rim_layer(size, c, rs, rr))
    img.alpha_composite(_hub_layer(size, c, rs * 0.22))
    return img.resize((px, px), RES.LANCZOS)


class Confetti:
    """Частицы конфетти на время празднования."""

    def __init__(self, w: int, h: int, count: int = T.CONFETTI_COUNT):
        self.w, self.h = w, h
        self.rng = random.Random()
        self.parts = [self._spawn(initial=True) for _ in range(count)]

    def _spawn(self, initial: bool) -> dict:
        r = self.rng
        return {
            "x": r.uniform(0, self.w),
            "y": r.uniform(-self.h * 0.4, 0) if initial else -r.uniform(8, 120),
            "vx": r.uniform(-150, 150),
            "vy": r.uniform(60, 300),
            "w": r.uniform(5, 11),
            "h": r.uniform(8, 17),
            "a": r.uniform(0, 360),
            "spin": r.uniform(-460, 460),
            "sway": r.uniform(0, 6.28),
            "color": r.choice(T.CONFETTI_COLORS),
        }

    def update(self, dt: float) -> None:
        for p in self.parts:
            p["vy"] += 950.0 * dt
            p["sway"] += dt * 3.4
            p["x"] += (p["vx"] + math.sin(p["sway"]) * 45.0) * dt
            p["y"] += p["vy"] * dt
            p["a"] += p["spin"] * dt
            if p["y"] > self.h + 60 or p["x"] < -80 or p["x"] > self.w + 80:
                p.update(self._spawn(initial=False))

    def draw(self, img: Image.Image, fade: float = 1.0) -> None:
        draw = ImageDraw.Draw(img)
        for p in self.parts:
            if p["y"] > self.h + 40:
                continue
            ca = math.cos(math.radians(p["a"]))
            sa = math.sin(math.radians(p["a"]))
            hw, hh = p["w"] / 2.0, p["h"] / 2.0
            pts = [(p["x"] + dx * ca - dy * sa, p["y"] + dx * sa + dy * ca)
                   for dx, dy in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))]
            draw.polygon(pts, fill=rgba(p["color"], int(255 * fade)))
