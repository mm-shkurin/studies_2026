"""Shared BPMN PNG/XML drawing helpers for SE lab 5–6 generators."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Callable
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageFont

POOL_X = 40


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
    """Exit/entry points on shape borders (not centers) so edges do not cross labels."""
    sx, sy = center(src_box)
    dx, dy = center(dst_box)
    if abs(dx - sx) >= abs(dy - sy):
        if dx >= sx:
            return side_mid(src_box, "right"), side_mid(dst_box, "left")
        return side_mid(src_box, "left"), side_mid(dst_box, "right")
    if dy >= sy:
        return side_mid(src_box, "bottom"), side_mid(dst_box, "top")
    return side_mid(src_box, "top"), side_mid(dst_box, "bottom")


def default_edge_points(
    shapes: dict[str, tuple[float, float, float, float]],
    src: str,
    dst: str,
) -> list[tuple[float, float]]:
    a, b = dock_pair(shapes[src], shapes[dst])
    if abs(a[1] - b[1]) < 8:
        return [a, b]
    mid_x = (a[0] + b[0]) / 2
    return [a, (mid_x, a[1]), (mid_x, b[1]), b]


def down_then_into(
    shapes: dict[str, tuple[float, float, float, float]],
    src: str,
    dst: str,
) -> list[tuple[float, float]]:
    """Leave source downward, then enter destination from the left."""
    bot = side_mid(shapes[src], "bottom")
    left = side_mid(shapes[dst], "left")
    return [bot, (bot[0], left[1]), left]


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
    x0, y0 = pts[-2]
    x1, y1 = pts[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    L = 12
    a1 = (x1 - L * math.cos(ang - 0.4), y1 - L * math.sin(ang - 0.4))
    a2 = (x1 - L * math.cos(ang + 0.4), y1 - L * math.sin(ang + 0.4))
    if dashed:
        draw.line([a1, (x1, y1), a2], fill=color, width=width)
    else:
        draw.polygon([a1, (x1, y1), a2], fill=color)


# PNG fills (RGB) — service tasks are the brightest aqua
TASK_FILL = {
    "user": (197, 202, 233),
    "service": (128, 222, 234),
    "send": (255, 204, 128),
    "receive": (206, 147, 216),
}

# bpmn.io color extension (fill, stroke) for BPMNShape
KIND_BIOC: dict[str, tuple[str, str]] = {
    "service": ("#80DEEA", "#006064"),
    "user": ("#C5CAE9", "#283593"),
    "send": ("#FFCC80", "#E65100"),
    "receive": ("#CE93D8", "#6A1B9A"),
    "start": ("#A5D6A7", "#2E7D32"),
    "msg_start": ("#A5D6A7", "#2E7D32"),
    "end": ("#EF9A9A", "#C62828"),
    "xor": ("#FFF59D", "#F9A825"),
    "xor_join": ("#FFF59D", "#F9A825"),
    "ebg": ("#FFE082", "#FF8F00"),
    "timer": ("#E6EE9C", "#827717"),
}
POOL_BIOC = ("#ECEFF1", "#546E7A")


def render_diagram_png(
    path: Path,
    *,
    canvas: tuple[int, int],
    title: str,
    pools: list[tuple[str, str, float, float]],
    pool_w: float,
    shapes: dict[str, tuple[float, float, float, float]],
    nodes: dict[str, tuple[str, str]],
    flows: list[tuple],
    msg_flows: list[tuple],
    edge_points_fn: Callable[[str, str], list[tuple[float, float]]],
    message_points_fn: Callable[[str, str], list[tuple[float, float]]],
) -> None:
    w_canvas, h_canvas = canvas
    img = Image.new("RGB", (w_canvas, h_canvas), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_s = load_font(12)
    font_t = load_font(16)

    draw.text((50, 25), title, font=font_t, fill=(30, 30, 30))

    for _, name, y, h in pools:
        draw_rounded(
            draw,
            [POOL_X, y, POOL_X + pool_w, y + h],
            (248, 250, 252),
            (60, 60, 60),
            2,
            4,
        )
        draw.rectangle([POOL_X, y, POOL_X + 36, y + h], outline=(60, 60, 60), width=2)
        for i, ch in enumerate(name):
            draw.text((POOL_X + 10, y + 20 + i * 16), ch, font=font_s, fill=(20, 20, 20))

    # Edges under shapes so arrows do not cover task labels
    for flow in flows:
        fid, src, dst = flow[0], flow[1], flow[2]
        name = flow[3] if len(flow) > 3 else ""
        pts = edge_points_fn(src, dst)
        arrow(draw, pts, (30, 30, 30), dashed=False)
        if name:
            mx = sum(p[0] for p in pts) / len(pts)
            my = sum(p[1] for p in pts) / len(pts) - 12
            draw.text((mx - 10, my), name, font=font_s, fill=(20, 80, 20))

    for _mid, mname, src, dst in msg_flows:
        pts = message_points_fn(src, dst)
        arrow(draw, pts, (20, 90, 160), dashed=True)
        mx = sum(p[0] for p in pts) / len(pts)
        my = min(p[1] for p in pts) - 14
        draw.text((mx - 40, my), mname, font=font_s, fill=(20, 90, 160))

    for nid, (kind, label) in nodes.items():
        box = shapes[nid]
        x, y, w, h = box
        rect = [x, y, x + w, y + h]
        if kind == "start":
            draw_circle(draw, box, (165, 214, 167), (46, 125, 50), 2)
        elif kind == "msg_start":
            draw_circle(draw, box, (165, 214, 167), (46, 125, 50), 2)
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
        elif kind == "xor_join":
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
            fill = TASK_FILL.get(kind, (245, 245, 245))
            outline = (0, 96, 100) if kind == "service" else (40, 40, 40)
            draw_rounded(draw, rect, fill, outline, 2, 8)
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

    draw.text(
        (50, h_canvas - 40),
        "Сплошная стрелка — sequence flow; штриховая — message flow. isExecutable=false.",
        font=font_s,
        fill=(80, 80, 80),
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG")


def xml_bounds(shapes: dict[str, tuple[float, float, float, float]], nid: str) -> str:
    x, y, w, h = shapes[nid]
    return f'<dc:Bounds x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" />'


def xml_edge(fid: str, pts: list[tuple[float, float]], label: str = "") -> str:
    waypoints = "\n".join(f'        <di:waypoint x="{x:.0f}" y="{y:.0f}" />' for x, y in pts)
    lab = ""
    if label:
        # Label near midpoint of the longest segment, above the line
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
    return (
        f'      <d:BPMNEdge id="edge_{fid}" bpmnElement="{fid}">\n'
        f"{waypoints}{lab}\n"
        f"      </d:BPMNEdge>"
    )


def cond(expr: str) -> str:
    return (
        f'<b:conditionExpression xsi:type="b:tFormalExpression">'
        f"{escape(expr)}</b:conditionExpression>"
    )


def definitions_open(defs_id: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<b:definitions xmlns:b="http://www.omg.org/spec/BPMN/20100524/MODEL"
               xmlns:d="http://www.omg.org/spec/BPMN/20100524/DI"
               xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
               xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
               xmlns:bioc="http://bpmn.io/schema/bpmn/biocolor/1.0"
               xmlns:color="http://www.omg.org/spec/BPMN/non-normative/color/1.0"
               xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
               id="{defs_id}"
               targetNamespace="urn:omgtu:software-engineering:variant-10-taxipark"
               exporter="Studies2026 lab6 generator">
'''


def _shape_color_attrs(fill: str, stroke: str) -> str:
    return (
        f' bioc:stroke="{stroke}" bioc:fill="{fill}"'
        f' color:background-color="{fill}" color:border-color="{stroke}"'
    )


def write_di_plane(
    *,
    diagram_id: str,
    plane_id: str,
    collab_id: str,
    pools: list[tuple[str, str, float, float]],
    pool_w: float,
    shapes: dict[str, tuple[float, float, float, float]],
    flows: list[tuple],
    msg_flows: list[tuple],
    edge_points_fn: Callable[[str, str], list[tuple[float, float]]],
    message_points_fn: Callable[[str, str], list[tuple[float, float]]],
    nodes: dict[str, tuple[str, str]] | None = None,
) -> str:
    parts = [
        f'  <d:BPMNDiagram id="{diagram_id}">',
        f'    <d:BPMNPlane id="{plane_id}" bpmnElement="{collab_id}">',
    ]
    pool_fill, pool_stroke = POOL_BIOC
    pool_attrs = _shape_color_attrs(pool_fill, pool_stroke)
    for pid, _name, y, h in pools:
        parts.append(
            f'      <d:BPMNShape id="shape_{pid}" bpmnElement="{pid}" isHorizontal="true"{pool_attrs}>\n'
            f'        <dc:Bounds x="{POOL_X}" y="{y:.0f}" width="{pool_w:.0f}" height="{h:.0f}" />\n'
            f"      </d:BPMNShape>"
        )
    for nid in shapes:
        color_attrs = ""
        if nodes and nid in nodes:
            kind = nodes[nid][0]
            if kind in KIND_BIOC:
                color_attrs = _shape_color_attrs(*KIND_BIOC[kind])
        parts.append(
            f'      <d:BPMNShape id="shape_{nid}" bpmnElement="{nid}" isMarkerVisible="true"{color_attrs}>\n'
            f"        {xml_bounds(shapes, nid)}\n"
            f"      </d:BPMNShape>"
        )
    for flow in flows:
        fid, src, dst = flow[0], flow[1], flow[2]
        label = flow[3] if len(flow) > 3 else ""
        parts.append(xml_edge(fid, edge_points_fn(src, dst), label))
    for mid, mname, src, dst in msg_flows:
        parts.append(xml_edge(mid, message_points_fn(src, dst), mname))
    parts.append("    </d:BPMNPlane>")
    parts.append("  </d:BPMNDiagram>")
    parts.append("</b:definitions>")
    return "\n".join(parts) + "\n"
