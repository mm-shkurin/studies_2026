#!/usr/bin/env python3
"""Clean draw.io UML: short link numbers + legend; activity with absolute grid."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "diagrams" / "drawio"


def mxfile(name: str, width: int, height: int, body: str) -> str:
    return f"""<mxfile host="app.diagrams.net" agent="studies2026-rgr-clean" version="22.1.0">
  <diagram id="{escape(name)}" name="{escape(name)}">
    <mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{width}" pageHeight="{height}" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
{body}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""


def cell(cid: str, value: str, x: float, y: float, w: float, h: float, style: str) -> str:
    return (
        f'        <mxCell id="{cid}" value="{escape(value)}" style="{style}" vertex="1" parent="1">\n'
        f'          <mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/>\n'
        f"        </mxCell>\n"
    )


def edge(
    cid: str,
    source: str,
    target: str,
    value: str = "",
    *,
    dashed: bool = False,
    points: list[tuple[float, float]] | None = None,
    exit_xy: tuple[float, float] | None = None,
    entry_xy: tuple[float, float] | None = None,
    label_dy: float = -12,
) -> str:
    dash = "dashed=1;dashPattern=6 6;" if dashed else ""
    ports = ""
    if exit_xy:
        ports += f"exitX={exit_xy[0]};exitY={exit_xy[1]};exitDx=0;exitDy=0;"
    if entry_xy:
        ports += f"entryX={entry_xy[0]};entryY={entry_xy[1]};entryDx=0;entryDy=0;"
    style = (
        "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
        "strokeColor=#000000;strokeWidth=1;endArrow=block;endFill=1;"
        "fontFamily=Times New Roman;fontSize=11;labelBackgroundColor=#ffffff;"
        f"{dash}{ports}"
    )
    pts_xml = ""
    if points:
        pts_xml = (
            '            <Array as="points">\n'
            + "\n".join(f'              <mxPoint x="{px}" y="{py}"/>' for px, py in points)
            + "\n            </Array>\n"
        )
    geo = (
        '          <mxGeometry relative="1" as="geometry">\n'
        f"{pts_xml}"
        f'            <mxPoint as="offset" x="0" y="{label_dy}"/>\n'
        "          </mxGeometry>\n"
    )
    return (
        f'        <mxCell id="{cid}" value="{escape(value)}" style="{style}" edge="1" parent="1" '
        f'source="{source}" target="{target}">\n{geo}        </mxCell>\n'
    )


OBJ = (
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;"
    "fontFamily=Times New Roman;fontSize=12;align=center;verticalAlign=middle;"
)
ACT = (
    "rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;arcSize=40;"
    "fontFamily=Times New Roman;fontSize=12;align=center;verticalAlign=middle;"
)
DIAMOND = (
    "rhombus;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;"
    "fontFamily=Times New Roman;fontSize=11;align=center;verticalAlign=middle;"
)
START = "ellipse;html=1;aspect=fixed;fillColor=#000000;strokeColor=#000000;"
END = "ellipse;html=1;aspect=fixed;fillColor=#ffffff;strokeColor=#000000;strokeWidth=2;"
NOTE = (
    "shape=note;whiteSpace=wrap;html=1;size=14;fillColor=#ffffcc;strokeColor=#000000;"
    "fontFamily=Times New Roman;fontSize=11;align=left;verticalAlign=top;spacingLeft=4;"
)
LEGEND = (
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;align=left;"
    "verticalAlign=top;fontFamily=Times New Roman;fontSize=11;spacingLeft=8;spacingTop=6;"
)
LANE = (
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#f7f7f7;strokeColor=#000000;"
    "fontFamily=Times New Roman;fontSize=13;fontStyle=1;align=center;verticalAlign=top;spacingTop=6;"
)


def build_comm_c1() -> str:
    p: list[str] = []
    p.append(cell("client", "Клиент", 60, 60, 100, 48, OBJ))
    p.append(cell("ui", "OrderUI\n«boundary»", 240, 60, 120, 48, OBJ))
    p.append(cell("cui", "CatalogUI\n«boundary»", 440, 60, 120, 48, OBJ))
    p.append(cell("cat", "Catalog\n«entity»", 640, 60, 110, 48, OBJ))
    p.append(cell("ctrl", "OrderController\n«control»", 240, 220, 140, 55, OBJ))
    p.append(cell("ord", "Order\n«entity»", 460, 220, 110, 48, OBJ))
    p.append(cell("pay", "Payment\n«entity»", 640, 220, 110, 48, OBJ))
    p.append(cell("gw", "Платёжный\nпровайдер", 240, 380, 120, 48, OBJ))
    p.append(cell("ntf", "NotificationService\n«control»", 460, 380, 150, 48, OBJ))

    p.append(edge("e1", "client", "ui", "1, 3, 5", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e2", "ui", "cui", "2", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e3", "cui", "cat", "2.1", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e4", "ui", "ctrl", "4, 6", exit_xy=(0.5, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("e5", "ctrl", "ord", "4.1, 4.3, 6.4", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e6", "ctrl", "pay", "6.1, 6.3", exit_xy=(1, 0.7), entry_xy=(0, 0.5), label_dy=12))
    p.append(edge("e7", "ctrl", "cat", "4.2, 6.6", exit_xy=(1, 0), entry_xy=(0.5, 1),
                  points=[(400, 160), (695, 160)], label_dy=-14))
    p.append(edge("e8", "ctrl", "gw", "6.2", exit_xy=(0.5, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("e9", "ctrl", "ntf", "6.5", exit_xy=(1, 1), entry_xy=(0, 0),
                  points=[(400, 340)], label_dy=-10))

    legend = (
        "<b>Легенда сообщений</b><br>"
        "1 — открыть оформление<br>"
        "2 — показать каталог()<br>"
        "2.1 — getAvailableProducts()<br>"
        "3 — выбрать позиции и слот<br>"
        "4 — createOrder(...)<br>"
        "4.1 — create / addLines / setSlot<br>"
        "4.2 — reserveStock()<br>"
        "4.3 — calculateTotal(); AWAITING_PAYMENT<br>"
        "5 — подтвердить оплату<br>"
        "6 — processPayment()<br>"
        "6.1 — create Payment<br>"
        "6.2 — charge()<br>"
        "6.3 — setStatus(SUCCEEDED|FAILED)<br>"
        "6.4 — setStatus(PAID|PAYMENT_FAILED)<br>"
        "6.5 — notifyStaff() при успехе<br>"
        "6.6 — releaseStock() при отказе"
    )
    p.append(cell("leg", legend, 800, 40, 280, 340, LEGEND))
    p.append(
        cell(
            "note",
            "Контроллер координирует резерв, расчёт, оплату и уведомление.\n"
            "DRAFT → AWAITING_PAYMENT → PAID или PAYMENT_FAILED.",
            800,
            400,
            280,
            70,
            NOTE,
        )
    )
    return mxfile("03_collaboration_order", 1120, 500, "".join(p))


def build_comm_k1() -> str:
    p: list[str] = []
    p.append(cell("cour", "Курьер", 60, 80, 100, 48, OBJ))
    p.append(cell("cui", "CourierUI\n«boundary»", 240, 80, 120, 48, OBJ))
    p.append(cell("ctrl", "OrderController\n«control»", 440, 80, 140, 55, OBJ))
    p.append(cell("ord", "Order\n«entity»", 660, 80, 110, 48, OBJ))
    p.append(cell("ntf", "NotificationService\n«control»", 440, 260, 150, 48, OBJ))
    p.append(cell("cli", "Клиент", 660, 260, 100, 48, OBJ))

    p.append(edge("e1", "cour", "cui", "1, 3, 5a/5b", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e2", "cui", "ctrl", "2, 4, 6a/6b", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e3", "ctrl", "ord", "2.1, 4.1, 6.1", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e4", "ctrl", "ntf", "6.2", exit_xy=(0.5, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("e5", "ntf", "cli", "6.3", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))

    legend = (
        "<b>Легенда сообщений</b><br>"
        "1 — открыть назначенные заказы<br>"
        "2 — listAssigned(courierId)<br>"
        "2.1 — findByCourier(ASSIGNED)<br>"
        "3 — начать доставку<br>"
        "4 — startDelivery(orderId)<br>"
        "4.1 — setStatus(IN_DELIVERY)<br>"
        "5a — подтвердить вручение<br>"
        "5b — зафиксировать срыв<br>"
        "6a — markDelivered()<br>"
        "6b — reportFailure()<br>"
        "6.1 — setStatus(DELIVERED|FAILED_DELIVERY)<br>"
        "6.2 — notifyClient(...)<br>"
        "6.3 — уведомление клиенту"
    )
    p.append(cell("leg", legend, 820, 40, 280, 260, LEGEND))
    p.append(
        cell(
            "note",
            "Курьер работает только через CourierUI.\n"
            "Смена статуса и уведомление — контроллер.\n"
            "Предусловие: заказ ASSIGNED.",
            60,
            260,
            280,
            80,
            NOTE,
        )
    )
    return mxfile("06_collaboration_delivery", 1140, 380, "".join(p))


def build_activity_c1() -> str:
    p: list[str] = []
    p.append(cell("bg_c", "Клиент", 40, 40, 280, 1000, LANE))
    p.append(cell("bg_s", "Система", 340, 40, 420, 1000, LANE))

    p.append(cell("cs", "", 165, 90, 28, 28, START))
    p.append(cell("c1", "Открыть оформление заказа", 80, 140, 200, 44, ACT))
    p.append(cell("c2", "Выбрать позиции каталога", 80, 210, 200, 44, ACT))
    p.append(cell("c3", "Указать адрес и слот доставки", 80, 280, 200, 44, ACT))
    p.append(cell("c4", "Подтвердить оплату", 80, 540, 200, 44, ACT))

    p.append(cell("s1", "Создать заказ (DRAFT)", 400, 280, 220, 44, ACT))
    p.append(cell("s2", "Зарезервировать позиции", 400, 350, 220, 44, ACT))
    p.append(cell("sx1", "Резерв\nвозможен?", 445, 420, 120, 90, DIAMOND))
    p.append(cell("sdef", "Сообщить о дефиците", 600, 435, 140, 44, ACT))
    p.append(cell("se1", "", 655, 510, 28, 28, END))
    p.append(cell("s3", "Рассчитать стоимость", 400, 550, 220, 40, ACT))
    p.append(cell("s4", "Установить AWAITING_PAYMENT", 400, 610, 220, 44, ACT))
    p.append(cell("s5", "Показать сумму клиенту", 400, 680, 220, 40, ACT))
    p.append(cell("s6", "Создать Payment", 400, 760, 220, 40, ACT))
    p.append(cell("s7", "Запрос списания провайдеру", 400, 820, 220, 44, ACT))
    p.append(cell("sx2", "Оплата\nуспешна?", 445, 890, 120, 90, DIAMOND))
    p.append(cell("sok", "PAID; уведомить\nперсонал и клиента", 600, 870, 150, 55, ACT))
    p.append(cell("sfail", "PAYMENT_FAILED;\nснять резерв;\nуведомить клиента", 600, 950, 150, 60, ACT))
    p.append(cell("se2", "", 770, 885, 28, 28, END))
    p.append(cell("se3", "", 770, 965, 28, 28, END))

    for a, b in [
        ("cs", "c1"), ("c1", "c2"), ("c2", "c3"),
        ("s1", "s2"), ("s2", "sx1"), ("s3", "s4"), ("s4", "s5"),
        ("s6", "s7"), ("s7", "sx2"), ("sdef", "se1"),
        ("sok", "se2"), ("sfail", "se3"),
    ]:
        p.append(edge(f"f{a}{b}", a, b, label_dy=0))

    p.append(edge("e_yes1", "sx1", "s3", "да", exit_xy=(0.5, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("e_no1", "sx1", "sdef", "нет", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e_yes2", "sx2", "sok", "да", exit_xy=(1, 0.35), entry_xy=(0, 0.5), label_dy=-14))
    p.append(edge("e_no2", "sx2", "sfail", "нет", exit_xy=(1, 0.7), entry_xy=(0, 0.5), label_dy=14))

    p.append(edge("x1", "c3", "s1", "", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=0))
    p.append(edge("x2", "s5", "c4", "", exit_xy=(0, 0.5), entry_xy=(1, 0.5),
                  points=[(330, 700), (330, 562)], label_dy=0))
    p.append(edge("x3", "c4", "s6", "", exit_xy=(1, 0.5), entry_xy=(0, 0.5),
                  points=[(330, 562), (330, 780)], label_dy=0))
    return mxfile("04_activity_order", 820, 1060, "".join(p))


def build_activity_k1() -> str:
    p: list[str] = []
    p.append(cell("bg_k", "Курьер", 40, 40, 320, 920, LANE))
    p.append(cell("bg_s", "Система", 380, 40, 380, 920, LANE))

    p.append(cell("ks", "", 185, 90, 28, 28, START))
    p.append(cell("k1", "Открыть список\nназначенных заказов", 100, 140, 200, 50, ACT))
    p.append(cell("k2", "Выбрать заказ", 100, 300, 200, 40, ACT))
    p.append(cell("k3", "Начать доставку", 100, 370, 200, 40, ACT))
    p.append(cell("k4", "Прибыть по адресу\nполучателя", 100, 480, 200, 50, ACT))
    p.append(cell("kx", "Получатель\nпринял заказ?", 125, 560, 140, 100, DIAMOND))
    p.append(cell("kok", "Подтвердить вручение", 60, 720, 160, 44, ACT))
    p.append(cell("kno", "Зафиксировать срыв", 230, 720, 120, 44, ACT))

    p.append(cell("s1", "Показать заказы\nсо статусом ASSIGNED", 450, 200, 220, 50, ACT))
    p.append(cell("s2", "Установить IN_DELIVERY", 450, 400, 220, 40, ACT))
    p.append(cell("sx", "Результат\n= успех?", 490, 700, 130, 100, DIAMOND))
    p.append(cell("sok", "Статус DELIVERED;\nуведомить клиента", 410, 840, 160, 50, ACT))
    p.append(cell("sfail", "Статус FAILED_DELIVERY;\nуведомить клиента", 590, 840, 160, 50, ACT))
    p.append(cell("se1", "", 470, 920, 28, 28, END))
    p.append(cell("se2", "", 650, 920, 28, 28, END))

    for a, b in [("ks", "k1"), ("k2", "k3"), ("k4", "kx"), ("sok", "se1"), ("sfail", "se2")]:
        p.append(edge(f"f{a}{b}", a, b, label_dy=0))

    p.append(edge("ey1", "kx", "kok", "да", exit_xy=(0.2, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("en1", "kx", "kno", "нет", exit_xy=(0.8, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("ey2", "sx", "sok", "да", exit_xy=(0.2, 1), entry_xy=(0.5, 0), label_dy=0))
    p.append(edge("en2", "sx", "sfail", "нет", exit_xy=(0.8, 1), entry_xy=(0.5, 0), label_dy=0))

    p.append(edge("x1", "k1", "s1", "", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=0))
    p.append(edge("x2", "s1", "k2", "", exit_xy=(0, 0.5), entry_xy=(1, 0.5),
                  points=[(360, 225), (360, 320)], label_dy=0))
    p.append(edge("x3", "k3", "s2", "", exit_xy=(1, 0.5), entry_xy=(0, 0.5), label_dy=0))
    p.append(edge("x4", "s2", "k4", "", exit_xy=(0, 0.5), entry_xy=(1, 0.5),
                  points=[(360, 420), (360, 505)], label_dy=0))
    p.append(edge("x5", "kok", "sx", "", exit_xy=(1, 0.5), entry_xy=(0, 0.4),
                  points=[(360, 742)], label_dy=0))
    p.append(edge("x6", "kno", "sx", "", exit_xy=(1, 0.5), entry_xy=(0, 0.6),
                  points=[(360, 780)], label_dy=0))
    return mxfile("07_activity_delivery", 800, 980, "".join(p))


def msg_edge(cid: str, source: str, target: str) -> str:
    """Dashed message flow without edge text (labels are separate cells)."""
    style = (
        "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
        "strokeColor=#000000;strokeWidth=1;dashed=1;dashPattern=6 6;"
        "endArrow=open;endFill=0;"
    )
    return (
        f'        <mxCell id="{cid}" value="" style="{style}" edge="1" parent="1" '
        f'source="{source}" target="{target}">\n'
        '          <mxGeometry relative="1" as="geometry"/>\n'
        "        </mxCell>\n"
    )


def build_bpmn() -> str:
    """BPMN in draw.io: wide gutters; message labels as white text boxes between pools."""
    TASK = (
        "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;"
        "fontFamily=Times New Roman;fontSize=11;align=center;verticalAlign=middle;"
    )
    TASK_U = TASK + "fillColor=#fff2cc;"
    TASK_S = TASK + "fillColor=#dae8fc;"
    GW = "rhombus;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;"
    EV_S = "ellipse;html=1;aspect=fixed;fillColor=#ffffff;strokeColor=#000000;strokeWidth=2;"
    EV_E = "ellipse;html=1;aspect=fixed;fillColor=#ffffff;strokeColor=#000000;strokeWidth=3;"
    EV_T = "ellipse;html=1;aspect=fixed;fillColor=#000000;strokeColor=#000000;"
    POOL = "rounded=0;fillColor=#ffffff;strokeColor=#000000;"
    HDR = (
        "text;html=1;strokeColor=#000000;fillColor=#eeeeee;align=center;verticalAlign=middle;"
        "fontFamily=Times New Roman;fontSize=12;fontStyle=1;rotation=-90;"
    )
    LAB = (
        "text;html=1;strokeColor=none;fillColor=#ffffff;align=center;verticalAlign=middle;"
        "whiteSpace=wrap;fontFamily=Times New Roman;fontSize=10;fontColor=#000000;"
    )

    p: list[str] = []
    # Pools with 70px gutters between them for message labels
    # Client y=40 h=130; gap 170-240; System y=240 h=180; gap 420-500;
    # Pay y=500 h=110; gap 610-680; Florist y=680 h=90; gap 770-840; Courier y=840 h=120
    pools = [
        ("pc", "Клиент", 40, 40, 1320, 130),
        ("ps", "Система доставки", 40, 240, 1320, 180),
        ("pp", "Платёжный провайдер", 40, 500, 1320, 110),
        ("pf", "Флорист", 40, 680, 1320, 90),
        ("pk", "Курьер", 40, 840, 1320, 120),
    ]
    for cid, title, x, y, w, h in pools:
        p.append(cell(cid, "", x, y, w, h, POOL))
        p.append(cell(f"h_{cid}", title, x, y, 34, h, HDR))

    # --- Client ---
    p.append(cell("c0", "", 90, 85, 28, 28, EV_S))
    p.append(cell("c1", "Оформить заказ", 150, 75, 120, 48, TASK_U))
    p.append(cell("c2", "Ожидать результат\nоплаты", 320, 75, 130, 48, TASK))
    p.append(cell("cx1", "", 490, 85, 34, 34, GW))
    p.append(cell("c3", "Оплата\nподтверждена", 560, 75, 120, 48, TASK))
    p.append(cell("c4", "Ожидать итог\nдоставки", 730, 75, 120, 48, TASK))
    p.append(cell("cx2", "", 900, 85, 34, 34, GW))
    p.append(cell("c_ok", "", 980, 85, 28, 28, EV_E))
    p.append(cell("c_fp", "", 490, 130, 24, 24, EV_T))
    p.append(cell("c_fd", "", 900, 130, 24, 24, EV_T))
    p.append(cell("lc1", "успех", 520, 55, 45, 16, LAB))
    p.append(cell("lc2", "отказ", 530, 130, 45, 16, LAB))
    p.append(cell("lc3", "доставлено", 930, 55, 75, 16, LAB))
    p.append(cell("lc4", "срыв", 940, 130, 40, 16, LAB))
    p.append(cell("lc5", "доставлено", 1020, 88, 75, 16, LAB))
    p.append(cell("lc6", "отказ оплаты", 520, 150, 85, 16, LAB))
    p.append(cell("lc7", "срыв доставки", 930, 150, 95, 16, LAB))

    # --- System ---
    p.append(cell("s1", "Принять заказ", 150, 280, 110, 44, TASK_S))
    p.append(cell("s2", "DRAFT → резерв →\nAWAITING_PAYMENT", 300, 275, 150, 54, TASK_S))
    p.append(cell("s3", "Запрос\nсписания", 490, 280, 100, 44, TASK_S))
    p.append(cell("sx", "", 630, 285, 34, 34, GW))
    p.append(cell("s4", "PAID, уведомить\nфлориста", 700, 275, 130, 54, TASK_S))
    p.append(cell("s5", "READY →\nASSIGNED", 870, 280, 110, 44, TASK_S))
    p.append(cell("s6", "Назначить\nкурьера", 1020, 280, 110, 44, TASK_S))
    p.append(cell("s_fail", "PAYMENT_FAILED,\nснять резерв", 590, 350, 140, 48, TASK_S))
    p.append(cell("s_dok", "DELIVERED", 1020, 360, 100, 36, TASK_S))
    p.append(cell("s_df", "FAILED_DELIVERY", 1160, 360, 120, 36, TASK_S))
    p.append(cell("ls1", "успех", 650, 265, 40, 14, LAB))
    p.append(cell("ls2", "отказ", 650, 340, 40, 14, LAB))

    # --- Pay ---
    p.append(cell("pay1", "Списание", 490, 535, 100, 40, TASK_S))
    p.append(cell("px", "", 630, 540, 34, 34, GW))
    p.append(cell("pay_ok", "Успех", 700, 520, 80, 34, TASK))
    p.append(cell("pay_no", "Отказ", 700, 570, 80, 34, TASK))
    p.append(cell("lp1", "успех", 665, 515, 40, 14, LAB))
    p.append(cell("lp2", "отказ", 665, 575, 40, 14, LAB))

    # --- Florist / Courier ---
    p.append(cell("f1", "Сборка ASSEMBLING → READY", 700, 705, 180, 44, TASK_U))
    p.append(cell("k1", "IN_DELIVERY", 1020, 875, 110, 40, TASK_U))
    p.append(cell("kx", "", 1170, 880, 34, 34, GW))
    p.append(cell("k_ok", "Вручение", 1240, 860, 90, 34, TASK_U))
    p.append(cell("k_no", "Срыв", 1240, 910, 90, 34, TASK_U))
    p.append(cell("lk1", "да", 1195, 855, 28, 14, LAB))
    p.append(cell("lk2", "нет", 1195, 925, 28, 14, LAB))

    # Sequence flows
    seq = [
        ("c0", "c1"), ("c1", "c2"), ("c2", "cx1"), ("cx1", "c3"), ("cx1", "c_fp"),
        ("c3", "c4"), ("c4", "cx2"), ("cx2", "c_ok"), ("cx2", "c_fd"),
        ("s1", "s2"), ("s2", "s3"), ("s3", "sx"), ("sx", "s4"), ("sx", "s_fail"),
        ("s4", "s5"), ("s5", "s6"),
        ("pay1", "px"), ("px", "pay_ok"), ("px", "pay_no"),
        ("k1", "kx"), ("kx", "k_ok"), ("kx", "k_no"),
    ]
    for i, (a, b) in enumerate(seq):
        p.append(edge(f"seq{i}", a, b, label_dy=0))

    # Message flows (no text on edge) + gutter labels
    msgs = [
        ("m1", "c1", "s1", "заказ", 175, 195),
        ("m2", "s3", "pay1", "запрос оплаты", 505, 450),
        ("m3", "pay_ok", "sx", "успех списания", 740, 450),
        ("m4", "pay_no", "sx", "отказ списания", 800, 470),
        ("m5", "s4", "cx1", "подтверждение оплаты", 620, 195),
        ("m6", "s_fail", "cx1", "отказ оплаты", 545, 210),
        ("m7", "s4", "f1", "задание на сборку", 740, 630),
        ("m8", "f1", "s5", "READY", 900, 630),
        ("m9", "s6", "k1", "задание курьеру", 1080, 800),
        ("m10", "k_ok", "s_dok", "вручено", 1200, 800),
        ("m11", "k_no", "s_df", "срыв", 1300, 800),
        ("m12", "s_dok", "cx2", "доставлено", 980, 195),
        ("m13", "s_df", "cx2", "срыв доставки", 1120, 210),
    ]
    for mid, src, tgt, text, lx, ly in msgs:
        p.append(msg_edge(mid, src, tgt))
        p.append(cell(f"lm_{mid}", text, lx, ly, 120, 18, LAB))

    return mxfile("01_bpmn_order_delivery", 1420, 1000, "".join(p))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "01_bpmn_order_delivery.drawio": build_bpmn(),
        "03_collaboration_order.drawio": build_comm_c1(),
        "06_collaboration_delivery.drawio": build_comm_k1(),
        "04_activity_order.drawio": build_activity_c1(),
        "07_activity_delivery.drawio": build_activity_k1(),
    }
    for name, xml in files.items():
        (OUT / name).write_text(xml, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
