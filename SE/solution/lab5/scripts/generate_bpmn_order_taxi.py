#!/usr/bin/env python3
"""Generate BPMN 2.0 XML + PNG for SE lab 5 (TaxiPark: order taxi)."""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DIAGRAMS = ROOT / "diagrams"
IMG = ROOT / "img"

W, H = 2200, 1180
POOL_X, POOL_W = 40, 2120
POOLS = [
    ("participant_passenger", "Пассажир", 80, 300),
    ("participant_booking", "Система заказа такси", 420, 420),
    ("participant_payment", "Платёжный провайдер", 880, 240),
]

# Shared geometry for XML DI and PNG (x, y, w, h) relative to canvas
SHAPES: dict[str, tuple[float, float, float, float]] = {
    # Passenger
    "p_start": (160, 180, 40, 40),
    "p_route": (250, 160, 190, 74),
    "p_send": (490, 160, 190, 74),
    "p_end_sent": (730, 180, 40, 40),
    "p_notify": (1180, 180, 40, 40),
    "p_read": (1280, 160, 190, 74),
    "p_end": (1540, 180, 40, 40),
    # Booking
    "b_start": (250, 560, 40, 40),
    "b_search": (340, 540, 190, 74),
    "b_found": (580, 552, 50, 50),
    "b_hold": (700, 520, 200, 74),
    "b_price": (950, 520, 190, 74),
    "b_pay_req": (1190, 520, 190, 74),
    "b_ebg": (1410, 532, 50, 50),
    "b_pay_recv": (1520, 500, 180, 74),
    "b_timeout": (1520, 620, 40, 40),
    "b_paid": (1750, 512, 50, 50),
    "b_assign": (1860, 480, 190, 74),
    "b_confirm": (1860, 590, 190, 74),
    "b_ok": (2090, 505, 40, 40),
    "b_refuse_search": (580, 700, 200, 74),
    "b_end_search": (840, 720, 40, 40),
    "b_release": (1690, 700, 200, 74),
    "b_refuse_pay": (1940, 700, 160, 74),
    "b_end_pay": (2090, 720, 40, 40),
    # Payment
    "pay_start": (1190, 970, 40, 40),
    "pay_run": (1280, 950, 190, 74),
    "pay_send": (1520, 950, 190, 74),
    "pay_end": (1760, 970, 40, 40),
}

FLOWS = [
    ("p_f1", "p_start", "p_route"),
    ("p_f2", "p_route", "p_send"),
    ("p_f3", "p_send", "p_end_sent"),
    ("p_f4", "p_notify", "p_read"),
    ("p_f5", "p_read", "p_end"),
    ("b_f1", "b_start", "b_search"),
    ("b_f2", "b_search", "b_found"),
    ("b_f3", "b_found", "b_hold", "Да"),
    ("b_f4", "b_hold", "b_price"),
    ("b_f5", "b_price", "b_pay_req"),
    ("b_f6", "b_pay_req", "b_ebg"),
    ("b_f6a", "b_ebg", "b_pay_recv", "ответ"),
    ("b_f6b", "b_ebg", "b_timeout", "TTL"),
    ("b_f7", "b_pay_recv", "b_paid"),
    ("b_f8", "b_paid", "b_assign", "Да"),
    ("b_f9", "b_assign", "b_confirm"),
    ("b_f10", "b_confirm", "b_ok"),
    ("b_f11", "b_found", "b_refuse_search", "Нет"),
    ("b_f12", "b_refuse_search", "b_end_search"),
    ("b_f13", "b_paid", "b_release", "Нет"),
    ("b_f13t", "b_timeout", "b_release"),
    ("b_f14", "b_release", "b_refuse_pay"),
    ("b_f15", "b_refuse_pay", "b_end_pay"),
    ("pay_f1", "pay_start", "pay_run"),
    ("pay_f2", "pay_run", "pay_send"),
    ("pay_f3", "pay_send", "pay_end"),
]

MSG_FLOWS = [
    ("m_request", "Запрос поездки", "p_send", "b_start"),
    ("m_pay", "Запрос оплаты", "b_pay_req", "pay_start"),
    ("m_pay_res", "Результат оплаты", "pay_send", "b_pay_recv"),
    ("m_notify", "Уведомление", "b_confirm", "p_notify"),
    ("m_refuse_search", "Отказ поиска", "b_refuse_search", "p_notify"),
    ("m_refuse_pay", "Отказ оплаты", "b_refuse_pay", "p_notify"),
]

# bpmn.io colors: (fill, stroke). Service tasks = aqua highlight.
KIND_BIOC: dict[str, tuple[str, str]] = {
    "service": ("#80DEEA", "#006064"),
    "user": ("#C5CAE9", "#283593"),
    "send": ("#FFCC80", "#E65100"),
    "receive": ("#CE93D8", "#6A1B9A"),
    "start": ("#A5D6A7", "#2E7D32"),
    "msg_start": ("#A5D6A7", "#2E7D32"),
    "end": ("#EF9A9A", "#C62828"),
    "xor": ("#FFF59D", "#F9A825"),
    "ebg": ("#FFE082", "#FF8F00"),
    "timer": ("#E6EE9C", "#827717"),
}
POOL_BIOC = ("#ECEFF1", "#546E7A")

NODE_KINDS: dict[str, str] = {
    "p_start": "start",
    "p_route": "user",
    "p_send": "send",
    "p_end_sent": "end",
    "p_notify": "msg_start",
    "p_read": "user",
    "p_end": "end",
    "b_start": "msg_start",
    "b_search": "service",
    "b_found": "xor",
    "b_hold": "service",
    "b_price": "service",
    "b_pay_req": "send",
    "b_ebg": "ebg",
    "b_pay_recv": "receive",
    "b_timeout": "timer",
    "b_paid": "xor",
    "b_assign": "service",
    "b_confirm": "send",
    "b_ok": "end",
    "b_refuse_search": "send",
    "b_end_search": "end",
    "b_release": "service",
    "b_refuse_pay": "send",
    "b_end_pay": "end",
    "pay_start": "msg_start",
    "pay_run": "service",
    "pay_send": "send",
    "pay_end": "end",
}


def shape_color_attrs(kind: str | None) -> str:
    if not kind or kind not in KIND_BIOC:
        return ""
    fill, stroke = KIND_BIOC[kind]
    return (
        f' bioc:stroke="{stroke}" bioc:fill="{fill}"'
        f' color:background-color="{fill}" color:border-color="{stroke}"'
    )


def center(box: tuple[float, float, float, float]) -> tuple[float, float]:
    x, y, w, h = box
    return x + w / 2, y + h / 2


def load_font(size: int) -> ImageFont.ImageFont:
    for name in (
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\tahoma.ttf",
    ):
        path = Path(name)
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def draw_rounded(draw: ImageDraw.ImageDraw, box, fill, outline, width=2, radius=10):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_diamond(draw: ImageDraw.ImageDraw, box, fill, outline):
    x, y, w, h = box
    cx, cy = x + w / 2, y + h / 2
    pts = [(cx, y), (x + w, cy), (cx, y + h), (x, cy)]
    draw.polygon(pts, fill=fill, outline=outline)


def draw_circle(draw: ImageDraw.ImageDraw, box, fill, outline, width=2, thick=False):
    x, y, w, h = box
    draw.ellipse([x, y, x + w, y + h], fill=fill, outline=outline, width=width)
    if thick:
        draw.ellipse([x + 4, y + 4, x + w - 4, y + h - 4], outline=outline, width=2)


def text_size(draw: ImageDraw.ImageDraw, text: str, font) -> tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap(text: str, font, draw, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if text_size(draw, trial, font)[0] <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines or [text]


def draw_label(draw, box, text, font, fill=(20, 20, 20)):
    x, y, w, h = box
    lines = wrap(text, font, draw, int(w - 12))
    total_h = sum(text_size(draw, ln, font)[1] + 2 for ln in lines)
    ty = y + (h - total_h) / 2
    for ln in lines:
        tw, th = text_size(draw, ln, font)
        draw.text((x + (w - tw) / 2, ty), ln, font=font, fill=fill)
        ty += th + 2


def side_mid(box: tuple[float, float, float, float], side: str) -> tuple[float, float]:
    x, y, w, h = box
    if side == "left":
        return x, y + h / 2
    if side == "right":
        return x + w, y + h / 2
    if side == "top":
        return x + w / 2, y
    if side == "bottom":
        return x + w / 2, y + h
    return center(box)


def dock_pair(
    src_box: tuple[float, float, float, float],
    dst_box: tuple[float, float, float, float],
) -> tuple[tuple[float, float], tuple[float, float]]:
    sx, sy = center(src_box)
    dx, dy = center(dst_box)
    if abs(dx - sx) >= abs(dy - sy):
        if dx >= sx:
            return side_mid(src_box, "right"), side_mid(dst_box, "left")
        return side_mid(src_box, "left"), side_mid(dst_box, "right")
    if dy >= sy:
        return side_mid(src_box, "bottom"), side_mid(dst_box, "top")
    return side_mid(src_box, "top"), side_mid(dst_box, "bottom")


def edge_points(src: str, dst: str) -> list[tuple[float, float]]:
    sbox, dbox = SHAPES[src], SHAPES[dst]
    if src == "b_found" and dst == "b_refuse_search":
        bot, left = side_mid(sbox, "bottom"), side_mid(dbox, "left")
        return [bot, (bot[0], left[1]), left]
    if src == "b_paid" and dst == "b_release":
        bot, left = side_mid(sbox, "bottom"), side_mid(dbox, "left")
        return [bot, (bot[0], left[1]), left]
    if src == "b_ebg" and dst == "b_timeout":
        bot, left = side_mid(sbox, "bottom"), side_mid(dbox, "left")
        return [bot, (bot[0], left[1]), left]
    if src == "b_timeout" and dst == "b_release":
        right, top = side_mid(sbox, "right"), side_mid(dbox, "top")
        return [right, (top[0], right[1]), top]
    if src == "b_confirm" and dst == "b_ok":
        right, left = side_mid(sbox, "right"), side_mid(dbox, "left")
        return [right, (left[0], right[1]), left]
    a, b = dock_pair(sbox, dbox)
    if abs(a[1] - b[1]) < 8:
        return [a, b]
    mid_x = (a[0] + b[0]) / 2
    return [a, (mid_x, a[1]), (mid_x, b[1]), b]


def message_points(src: str, dst: str) -> list[tuple[float, float]]:
    sbox, dbox = SHAPES[src], SHAPES[dst]
    if src == "p_send" and dst == "b_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 400), (b[0], 400), b]
    if src == "b_pay_req" and dst == "pay_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 850), (b[0], 850), b]
    if src == "pay_send" and dst == "b_pay_recv":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 870), (b[0], 870), b]
    if dst == "p_notify":
        corridor = {"b_confirm": 380, "b_refuse_search": 400, "b_refuse_pay": 420}.get(src, 400)
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], corridor), (b[0], corridor), b]
    a, b = dock_pair(sbox, dbox)
    return [a, b]


def arrow(draw, pts, color, dashed=False, width=2):
    for i in range(len(pts) - 1):
        if dashed:
            x0, y0 = pts[i]
            x1, y1 = pts[i + 1]
            segs = max(int(math.hypot(x1 - x0, y1 - y0) / 10), 1)
            for s in range(segs):
                if s % 2:
                    continue
                t0, t1 = s / segs, min((s + 1) / segs, 1)
                draw.line(
                    [
                        (x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0),
                        (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1),
                    ],
                    fill=color,
                    width=width,
                )
        else:
            draw.line([pts[i], pts[i + 1]], fill=color, width=width)
    # arrow head
    x0, y0 = pts[-2]
    x1, y1 = pts[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    L = 12
    a1 = (x1 - L * math.cos(ang - 0.4), y1 - L * math.sin(ang - 0.4))
    a2 = (x1 - L * math.cos(ang + 0.4), y1 - L * math.sin(ang + 0.4))
    if dashed:
        # open arrow
        draw.line([a1, (x1, y1), a2], fill=color, width=width)
    else:
        draw.polygon([a1, (x1, y1), a2], fill=color)


def render_png(path: Path) -> None:
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_s = load_font(12)
    font_t = load_font(16)

    draw.text((50, 25), "Заказ такси (поиск → удержание → оплата → назначение)", font=font_t, fill=(30, 30, 30))

    for _, name, y, h in POOLS:
        draw_rounded(draw, [POOL_X, y, POOL_X + POOL_W, y + h], (248, 250, 252), (60, 60, 60), 2, 4)
        draw.rectangle([POOL_X, y, POOL_X + 36, y + h], outline=(60, 60, 60), width=2)
        # vertical label
        for i, ch in enumerate(name):
            draw.text((POOL_X + 10, y + 20 + i * 16), ch, font=font_s, fill=(20, 20, 20))

    # Edges under shapes so arrows do not cover task labels
    for flow in FLOWS:
        fid, src, dst = flow[0], flow[1], flow[2]
        name = flow[3] if len(flow) > 3 else ""
        pts = edge_points(src, dst)
        arrow(draw, pts, (30, 30, 30), dashed=False)
        if name:
            mx = sum(p[0] for p in pts) / len(pts)
            my = sum(p[1] for p in pts) / len(pts) - 12
            draw.text((mx - 10, my), name, font=font_s, fill=(20, 80, 20))

    for mid, mname, src, dst in MSG_FLOWS:
        pts = message_points(src, dst)
        arrow(draw, pts, (20, 90, 160), dashed=True)
        mx = sum(p[0] for p in pts) / len(pts)
        my = min(p[1] for p in pts) - 14
        draw.text((mx - 40, my), mname, font=font_s, fill=(20, 90, 160))

    task_fill = {
        "user": (197, 202, 233),
        "service": (128, 222, 234),
        "send": (255, 204, 128),
        "receive": (206, 147, 216),
    }

    nodes = {
        "p_start": ("start", "Обращение"),
        "p_route": ("user", "Указать точки маршрута"),
        "p_send": ("send", "Передать запрос"),
        "p_end_sent": ("end", "Запрос передан"),
        "p_notify": ("msg_start", "Уведомление"),
        "p_read": ("user", "Ознакомиться с результатом"),
        "p_end": ("end", "Обработка завершена"),
        "b_start": ("msg_start", "Запрос получен"),
        "b_search": ("service", "Найти свободных водителей"),
        "b_found": ("xor", "Водители найдены?"),
        "b_hold": ("service", "Создать заказ и удержать водителя"),
        "b_price": ("service", "Рассчитать стоимость"),
        "b_pay_req": ("send", "Запросить оплату"),
        "b_ebg": ("ebg", "Ждать ответ или TTL"),
        "b_pay_recv": ("receive", "Получить результат оплаты"),
        "b_timeout": ("timer", "Истёк TTL hold"),
        "b_paid": ("xor", "Оплата успешна?"),
        "b_assign": ("service", "Назначить водителя"),
        "b_confirm": ("send", "Подтвердить заказ"),
        "b_ok": ("end", "Заказ подтверждён"),
        "b_refuse_search": ("send", "Сообщить об отказе поиска"),
        "b_end_search": ("end", "Отказ поиска"),
        "b_release": ("service", "Снять удержание водителя"),
        "b_refuse_pay": ("send", "Сообщить об отказе оплаты"),
        "b_end_pay": ("end", "Отказ оплаты"),
        "pay_start": ("msg_start", "Запрос оплаты"),
        "pay_run": ("service", "Провести платёж"),
        "pay_send": ("send", "Вернуть результат"),
        "pay_end": ("end", "Платёж обработан"),
    }

    for nid, (kind, label) in nodes.items():
        box = SHAPES[nid]
        x, y, w, h = box
        rect = [x, y, x + w, y + h]
        if kind == "start":
            draw_circle(draw, box, (165, 214, 167), (46, 125, 50), 2)
        elif kind == "msg_start":
            draw_circle(draw, box, (165, 214, 167), (46, 125, 50), 2)
            # envelope hint
            draw.rectangle([x + 10, y + 14, x + 30, y + 26], outline=(46, 125, 50), width=1)
        elif kind == "end":
            draw_circle(draw, box, (239, 154, 154), (198, 40, 40), 3, thick=True)
        elif kind == "xor":
            draw_diamond(draw, box, (255, 245, 157), (249, 168, 37))
            cx, cy = center(box)
            draw.line([(cx - 8, cy - 8), (cx + 8, cy + 8)], fill=(249, 168, 37), width=2)
            draw.line([(cx - 8, cy + 8), (cx + 8, cy - 8)], fill=(249, 168, 37), width=2)
            tw, th = text_size(draw, label, font_s)
            draw.text((cx - tw / 2, y - th - 4), label, font=font_s, fill=(20, 20, 20))
            continue
        elif kind == "ebg":
            draw_diamond(draw, box, (255, 224, 130), (255, 143, 0))
            cx, cy = center(box)
            draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=(255, 143, 0), width=2)
            draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 143, 0))
            tw, th = text_size(draw, label, font_s)
            draw.text((cx - tw / 2, y - th - 4), label, font=font_s, fill=(20, 20, 20))
            continue
        elif kind == "timer":
            draw_circle(draw, box, (230, 238, 156), (130, 119, 23), 2)
            cx, cy = center(box)
            draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=(130, 119, 23), width=1)
            draw.line([(cx, cy), (cx, cy - 7)], fill=(130, 119, 23), width=2)
            draw.line([(cx, cy), (cx + 5, cy + 2)], fill=(130, 119, 23), width=2)
            tw, th = text_size(draw, label, font_s)
            draw.text((cx - tw / 2, y + h + 2), label, font=font_s, fill=(20, 20, 20))
            continue
        else:
            fill = task_fill.get(kind, (245, 245, 245))
            outline = (0, 96, 100) if kind == "service" else (40, 40, 40)
            draw_rounded(draw, rect, fill, outline, 2, 8)
            # marker
            if kind == "user":
                draw.ellipse([x + 8, y + 8, x + 18, y + 18], outline=(40, 40, 40), width=1)
            elif kind == "service":
                draw.ellipse([x + 8, y + 8, x + 20, y + 20], outline=(40, 40, 40), width=1)
                draw.ellipse([x + 11, y + 11, x + 17, y + 17], outline=(40, 40, 40), width=1)
            elif kind in ("send", "receive"):
                draw.polygon(
                    [(x + 8, y + 10), (x + 22, y + 10), (x + 15, y + 18)],
                    outline=(40, 40, 40),
                )
            draw_label(draw, (x, y + 8, w, h - 8), label, font)
            continue
        tw, th = text_size(draw, label, font_s)
        draw.text((x + w / 2 - tw / 2, y + h + 4), label, font=font_s, fill=(20, 20, 20))

    # legend
    draw.text((50, H - 40), "Сплошная стрелка — sequence flow; штриховая — message flow. isExecutable=false.", font=font_s, fill=(80, 80, 80))

    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG")


def xml_bounds(nid: str) -> str:
    x, y, w, h = SHAPES[nid]
    return f'<dc:Bounds x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" />'


def xml_edge(fid: str, pts: list[tuple[float, float]], label: str = "") -> str:
    waypoints = "\n".join(f'        <di:waypoint x="{x:.0f}" y="{y:.0f}" />' for x, y in pts)
    lab = ""
    if label:
        best_i, best_len = 0, -1.0
        for i in range(len(pts) - 1):
            ln = math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
            if ln > best_len:
                best_i, best_len = i, ln
        x0, y0 = pts[best_i]
        x1, y1 = pts[best_i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 14
        lw = max(56.0, min(180.0, 7.5 * len(label) + 20))
        lab = f"""
        <d:BPMNLabel>
          <dc:Bounds x="{mx - lw / 2:.0f}" y="{my:.0f}" width="{lw:.0f}" height="20" />
        </d:BPMNLabel>"""
    return f'      <d:BPMNEdge id="edge_{fid}" bpmnElement="{fid}">\n{waypoints}{lab}\n      </d:BPMNEdge>'


def write_bpmn(path: Path) -> None:
    messages = [
        ("msg_request", "Запрос поездки"),
        ("msg_pay", "Запрос оплаты"),
        ("msg_pay_res", "Результат оплаты"),
        ("msg_notify", "Уведомление пассажиру"),
    ]

    def cond(expr: str) -> str:
        return (
            f'<b:conditionExpression xsi:type="b:tFormalExpression">'
            f"{escape(expr)}</b:conditionExpression>"
        )

    pool_fill, pool_stroke = POOL_BIOC
    pool_attrs = (
        f' bioc:stroke="{pool_stroke}" bioc:fill="{pool_fill}"'
        f' color:background-color="{pool_fill}" color:border-color="{pool_stroke}"'
    )
    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<b:definitions xmlns:b="http://www.omg.org/spec/BPMN/20100524/MODEL"
               xmlns:d="http://www.omg.org/spec/BPMN/20100524/DI"
               xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
               xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
               xmlns:bioc="http://bpmn.io/schema/bpmn/biocolor/1.0"
               xmlns:color="http://www.omg.org/spec/BPMN/non-normative/color/1.0"
               xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
               id="defs_order_taxi"
               targetNamespace="urn:omgtu:software-engineering:variant-10-taxipark"
               exporter="Studies2026 lab5 generator">
  {"".join(f'<b:message id="{mid}" name="{escape(name)}" />' for mid, name in messages)}
  <b:process id="p_passenger" name="Пассажир" isExecutable="false">
    <b:startEvent id="p_start" name="Обращение"><b:outgoing>p_f1</b:outgoing></b:startEvent>
    <b:userTask id="p_route" name="Указать точки маршрута"><b:incoming>p_f1</b:incoming><b:outgoing>p_f2</b:outgoing></b:userTask>
    <b:sendTask id="p_send" name="Передать запрос" messageRef="msg_request"><b:incoming>p_f2</b:incoming><b:outgoing>p_f3</b:outgoing></b:sendTask>
    <b:endEvent id="p_end_sent" name="Запрос передан"><b:incoming>p_f3</b:incoming></b:endEvent>
    <b:startEvent id="p_notify" name="Уведомление">
      <b:outgoing>p_f4</b:outgoing>
      <b:messageEventDefinition id="msgdef_p_notify" messageRef="msg_notify" />
    </b:startEvent>
    <b:userTask id="p_read" name="Ознакомиться с результатом"><b:incoming>p_f4</b:incoming><b:outgoing>p_f5</b:outgoing></b:userTask>
    <b:endEvent id="p_end" name="Обработка завершена"><b:incoming>p_f5</b:incoming></b:endEvent>
    <b:sequenceFlow id="p_f1" sourceRef="p_start" targetRef="p_route" />
    <b:sequenceFlow id="p_f2" sourceRef="p_route" targetRef="p_send" />
    <b:sequenceFlow id="p_f3" sourceRef="p_send" targetRef="p_end_sent" />
    <b:sequenceFlow id="p_f4" sourceRef="p_notify" targetRef="p_read" />
    <b:sequenceFlow id="p_f5" sourceRef="p_read" targetRef="p_end" />
  </b:process>
  <b:process id="p_booking" name="Система заказа такси" isExecutable="false">
    <b:startEvent id="b_start" name="Запрос получен">
      <b:outgoing>b_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_b_start" messageRef="msg_request" />
    </b:startEvent>
    <b:serviceTask id="b_search" name="Найти свободных водителей"><b:incoming>b_f1</b:incoming><b:outgoing>b_f2</b:outgoing></b:serviceTask>
    <b:exclusiveGateway id="b_found" name="Водители найдены?" gatewayDirection="Diverging" default="b_f11">
      <b:incoming>b_f2</b:incoming><b:outgoing>b_f3</b:outgoing><b:outgoing>b_f11</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="b_hold" name="Создать заказ и удержать водителя"><b:incoming>b_f3</b:incoming><b:outgoing>b_f4</b:outgoing></b:serviceTask>
    <b:serviceTask id="b_price" name="Рассчитать стоимость"><b:incoming>b_f4</b:incoming><b:outgoing>b_f5</b:outgoing></b:serviceTask>
    <b:sendTask id="b_pay_req" name="Запросить оплату" messageRef="msg_pay"><b:incoming>b_f5</b:incoming><b:outgoing>b_f6</b:outgoing></b:sendTask>
    <b:eventBasedGateway id="b_ebg" name="Ждать ответ или TTL" gatewayDirection="Diverging">
      <b:incoming>b_f6</b:incoming><b:outgoing>b_f6a</b:outgoing><b:outgoing>b_f6b</b:outgoing>
    </b:eventBasedGateway>
    <b:receiveTask id="b_pay_recv" name="Получить результат оплаты" messageRef="msg_pay_res"><b:incoming>b_f6a</b:incoming><b:outgoing>b_f7</b:outgoing></b:receiveTask>
    <b:intermediateCatchEvent id="b_timeout" name="Истёк TTL hold">
      <b:incoming>b_f6b</b:incoming><b:outgoing>b_f13t</b:outgoing>
      <b:timerEventDefinition id="timer_b_timeout" />
    </b:intermediateCatchEvent>
    <b:exclusiveGateway id="b_paid" name="Оплата успешна?" gatewayDirection="Diverging" default="b_f13">
      <b:incoming>b_f7</b:incoming><b:outgoing>b_f8</b:outgoing><b:outgoing>b_f13</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="b_assign" name="Назначить водителя"><b:incoming>b_f8</b:incoming><b:outgoing>b_f9</b:outgoing></b:serviceTask>
    <b:sendTask id="b_confirm" name="Подтвердить заказ" messageRef="msg_notify"><b:incoming>b_f9</b:incoming><b:outgoing>b_f10</b:outgoing></b:sendTask>
    <b:endEvent id="b_ok" name="Заказ подтверждён"><b:incoming>b_f10</b:incoming></b:endEvent>
    <b:sendTask id="b_refuse_search" name="Сообщить об отказе поиска" messageRef="msg_notify"><b:incoming>b_f11</b:incoming><b:outgoing>b_f12</b:outgoing></b:sendTask>
    <b:endEvent id="b_end_search" name="Отказ поиска"><b:incoming>b_f12</b:incoming></b:endEvent>
    <b:serviceTask id="b_release" name="Снять удержание водителя"><b:incoming>b_f13</b:incoming><b:incoming>b_f13t</b:incoming><b:outgoing>b_f14</b:outgoing></b:serviceTask>
    <b:sendTask id="b_refuse_pay" name="Сообщить об отказе оплаты" messageRef="msg_notify"><b:incoming>b_f14</b:incoming><b:outgoing>b_f15</b:outgoing></b:sendTask>
    <b:endEvent id="b_end_pay" name="Отказ оплаты"><b:incoming>b_f15</b:incoming></b:endEvent>
    <b:sequenceFlow id="b_f1" sourceRef="b_start" targetRef="b_search" />
    <b:sequenceFlow id="b_f2" sourceRef="b_search" targetRef="b_found" />
    <b:sequenceFlow id="b_f3" sourceRef="b_found" targetRef="b_hold" name="Да">{cond('drivers_found = true')}</b:sequenceFlow>
    <b:sequenceFlow id="b_f4" sourceRef="b_hold" targetRef="b_price" />
    <b:sequenceFlow id="b_f5" sourceRef="b_price" targetRef="b_pay_req" />
    <b:sequenceFlow id="b_f6" sourceRef="b_pay_req" targetRef="b_ebg" />
    <b:sequenceFlow id="b_f6a" sourceRef="b_ebg" targetRef="b_pay_recv" name="ответ" />
    <b:sequenceFlow id="b_f6b" sourceRef="b_ebg" targetRef="b_timeout" name="TTL" />
    <b:sequenceFlow id="b_f7" sourceRef="b_pay_recv" targetRef="b_paid" />
    <b:sequenceFlow id="b_f8" sourceRef="b_paid" targetRef="b_assign" name="Да">{cond('payment_ok = true')}</b:sequenceFlow>
    <b:sequenceFlow id="b_f9" sourceRef="b_assign" targetRef="b_confirm" />
    <b:sequenceFlow id="b_f10" sourceRef="b_confirm" targetRef="b_ok" />
    <b:sequenceFlow id="b_f11" sourceRef="b_found" targetRef="b_refuse_search" name="Нет" />
    <b:sequenceFlow id="b_f12" sourceRef="b_refuse_search" targetRef="b_end_search" />
    <b:sequenceFlow id="b_f13" sourceRef="b_paid" targetRef="b_release" name="Нет" />
    <b:sequenceFlow id="b_f13t" sourceRef="b_timeout" targetRef="b_release" />
    <b:sequenceFlow id="b_f14" sourceRef="b_release" targetRef="b_refuse_pay" />
    <b:sequenceFlow id="b_f15" sourceRef="b_refuse_pay" targetRef="b_end_pay" />
  </b:process>
  <b:process id="p_payment" name="Платёжный провайдер" isExecutable="false">
    <b:startEvent id="pay_start" name="Запрос оплаты">
      <b:outgoing>pay_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_pay_start" messageRef="msg_pay" />
    </b:startEvent>
    <b:serviceTask id="pay_run" name="Провести платёж"><b:incoming>pay_f1</b:incoming><b:outgoing>pay_f2</b:outgoing></b:serviceTask>
    <b:sendTask id="pay_send" name="Вернуть результат" messageRef="msg_pay_res"><b:incoming>pay_f2</b:incoming><b:outgoing>pay_f3</b:outgoing></b:sendTask>
    <b:endEvent id="pay_end" name="Платёж обработан"><b:incoming>pay_f3</b:incoming></b:endEvent>
    <b:sequenceFlow id="pay_f1" sourceRef="pay_start" targetRef="pay_run" />
    <b:sequenceFlow id="pay_f2" sourceRef="pay_run" targetRef="pay_send" />
    <b:sequenceFlow id="pay_f3" sourceRef="pay_send" targetRef="pay_end" />
  </b:process>
  <b:collaboration id="collab_order_taxi" name="Заказ такси">
    <b:participant id="participant_passenger" name="Пассажир" processRef="p_passenger" />
    <b:participant id="participant_booking" name="Система заказа такси" processRef="p_booking" />
    <b:participant id="participant_payment" name="Платёжный провайдер" processRef="p_payment" />
    <b:messageFlow id="m_request" name="Запрос поездки" sourceRef="p_send" targetRef="b_start" messageRef="msg_request" />
    <b:messageFlow id="m_pay" name="Запрос оплаты" sourceRef="b_pay_req" targetRef="pay_start" messageRef="msg_pay" />
    <b:messageFlow id="m_pay_res" name="Результат оплаты" sourceRef="pay_send" targetRef="b_pay_recv" messageRef="msg_pay_res" />
    <b:messageFlow id="m_notify" name="Уведомление" sourceRef="b_confirm" targetRef="p_notify" messageRef="msg_notify" />
    <b:messageFlow id="m_refuse_search" name="Отказ поиска" sourceRef="b_refuse_search" targetRef="p_notify" messageRef="msg_notify" />
    <b:messageFlow id="m_refuse_pay" name="Отказ оплаты" sourceRef="b_refuse_pay" targetRef="p_notify" messageRef="msg_notify" />
  </b:collaboration>
  <d:BPMNDiagram id="diagram_order_taxi">
    <d:BPMNPlane id="plane_order_taxi" bpmnElement="collab_order_taxi">
      <d:BPMNShape id="shape_participant_passenger" bpmnElement="participant_passenger" isHorizontal="true"{pool_attrs}>
        <dc:Bounds x="{POOL_X}" y="80" width="{POOL_W}" height="300" />
      </d:BPMNShape>
      <d:BPMNShape id="shape_participant_booking" bpmnElement="participant_booking" isHorizontal="true"{pool_attrs}>
        <dc:Bounds x="{POOL_X}" y="420" width="{POOL_W}" height="420" />
      </d:BPMNShape>
      <d:BPMNShape id="shape_participant_payment" bpmnElement="participant_payment" isHorizontal="true"{pool_attrs}>
        <dc:Bounds x="{POOL_X}" y="880" width="{POOL_W}" height="240" />
      </d:BPMNShape>
'''
    for nid in SHAPES:
        attrs = shape_color_attrs(NODE_KINDS.get(nid))
        xml += (
            f'      <d:BPMNShape id="shape_{nid}" bpmnElement="{nid}" '
            f'isMarkerVisible="true"{attrs}>\n'
            f'        {xml_bounds(nid)}\n'
            f'      </d:BPMNShape>\n'
        )

    for flow in FLOWS:
        fid, src, dst = flow[0], flow[1], flow[2]
        label = flow[3] if len(flow) > 3 else ""
        xml += xml_edge(fid, edge_points(src, dst), label) + "\n"
    for mid, mname, src, dst in MSG_FLOWS:
        xml += xml_edge(mid, message_points(src, dst), mname) + "\n"

    xml += """    </d:BPMNPlane>
  </d:BPMNDiagram>
</b:definitions>
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml, encoding="utf-8")


def main() -> None:
    DIAGRAMS.mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    bpmn = DIAGRAMS / "01_bpmn_order_taxi.bpmn"
    png = DIAGRAMS / "01_bpmn_order_taxi.png"
    img_ru = IMG / "01_заказ_такси.png"
    write_bpmn(bpmn)
    render_png(png)
    render_png(img_ru)
    print(f"wrote {bpmn}")
    print(f"wrote {png}")
    print(f"wrote {img_ru}")


if __name__ == "__main__":
    main()
