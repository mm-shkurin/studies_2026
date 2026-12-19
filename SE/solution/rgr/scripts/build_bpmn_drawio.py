#!/usr/bin/env python3
"""BPMN draw.io: native swimlanes + wide gutters + minimal message labels."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[1] / "diagrams" / "drawio" / "01_bpmn_order_delivery.drawio"

SWIM = (
    "swimlane;horizontal=0;startSize=48;fillColor=#ffffff;strokeColor=#000000;"
    "fontFamily=Times New Roman;fontSize=14;fontStyle=1;whiteSpace=wrap;html=1;"
)
TASK = (
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;"
    "fontFamily=Times New Roman;fontSize=13;align=center;verticalAlign=middle;"
)
TASK_U = TASK + "fillColor=#fff2cc;"
TASK_S = TASK + "fillColor=#dae8fc;"
GW = "rhombus;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;"
EV_S = "ellipse;html=1;aspect=fixed;fillColor=#ffffff;strokeColor=#000000;strokeWidth=2;"
EV_E = "ellipse;html=1;aspect=fixed;fillColor=#ffffff;strokeColor=#000000;strokeWidth=3;"
EV_T = "ellipse;html=1;aspect=fixed;fillColor=#000000;strokeColor=#000000;"
LAB = (
    "text;html=1;strokeColor=#999999;fillColor=#ffffff;align=center;verticalAlign=middle;"
    "fontFamily=Times New Roman;fontSize=12;fontColor=#000000;"
)


def cell(cid, value, x, y, w, h, style, parent="1"):
    return (
        f'        <mxCell id="{cid}" value="{escape(value)}" style="{style}" vertex="1" parent="{parent}">\n'
        f'          <mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/>\n'
        f"        </mxCell>\n"
    )


def edge(cid, src, tgt, *, parent="1", dashed=False, points=None, exit_xy=None, entry_xy=None):
    end = "endArrow=open;endFill=0;" if dashed else "endArrow=block;endFill=1;"
    dash = "dashed=1;dashPattern=8 8;" if dashed else ""
    ports = ""
    if exit_xy:
        ports += f"exitX={exit_xy[0]};exitY={exit_xy[1]};exitDx=0;exitDy=0;"
    if entry_xy:
        ports += f"entryX={entry_xy[0]};entryY={entry_xy[1]};entryDx=0;entryDy=0;"
    style = (
        "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
        f"strokeColor=#000000;strokeWidth=1;{end}{dash}{ports}"
    )
    if points:
        arr = "\n".join(f'              <mxPoint x="{x}" y="{y}"/>' for x, y in points)
        geo = (
            '          <mxGeometry relative="1" as="geometry">\n'
            f'            <Array as="points">\n{arr}\n            </Array>\n'
            "          </mxGeometry>\n"
        )
    else:
        geo = '          <mxGeometry relative="1" as="geometry"/>\n'
    return (
        f'        <mxCell id="{cid}" value="" style="{style}" edge="1" parent="{parent}" '
        f'source="{src}" target="{tgt}">\n{geo}        </mxCell>\n'
    )


def main():
    p = []
    # Wide gutters between pools (~90px)
    # Client 40-200, gap, Sys 290-540, gap, Pay 630-780, gap, Flor 870-990, gap, Cour 1080-1230
    for cid, title, y, h in [
        ("pc", "Клиент", 40, 160),
        ("ps", "Система доставки", 290, 250),
        ("pp", "Платёжный провайдер", 630, 150),
        ("pf", "Флорист", 870, 120),
        ("pk", "Курьер", 1080, 150),
    ]:
        p.append(cell(cid, title, 40, y, 1700, h, SWIM))

    # Client
    p.append(cell("c0", "", 40, 55, 32, 32, EV_S, "pc"))
    p.append(cell("c1", "Оформить заказ", 110, 45, 150, 52, TASK_U, "pc"))
    p.append(cell("c2", "Ожидать результат оплаты", 330, 45, 180, 52, TASK, "pc"))
    p.append(cell("cx1", "", 580, 50, 44, 44, GW, "pc"))
    p.append(cell("c3", "Оплата подтверждена", 700, 45, 160, 52, TASK, "pc"))
    p.append(cell("c4", "Ожидать итог доставки", 940, 45, 160, 52, TASK, "pc"))
    p.append(cell("cx2", "", 1180, 50, 44, 44, GW, "pc"))
    p.append(cell("c_ok", "", 1320, 55, 32, 32, EV_E, "pc"))
    p.append(cell("c_fp", "", 580, 115, 28, 28, EV_T, "pc"))
    p.append(cell("c_fd", "", 1180, 115, 28, 28, EV_T, "pc"))
    p.append(cell("t1", "успех", 635, 30, 50, 18, LAB, "pc"))
    p.append(cell("t2", "отказ", 510, 110, 50, 18, LAB, "pc"))
    p.append(cell("t3", "доставлено", 1235, 30, 90, 18, LAB, "pc"))
    p.append(cell("t4", "срыв", 1110, 110, 45, 18, LAB, "pc"))

    for a, b in [("c0", "c1"), ("c1", "c2"), ("c2", "cx1"), ("cx1", "c3"), ("c3", "c4"), ("c4", "cx2"), ("cx2", "c_ok")]:
        p.append(edge(f"e_{a}_{b}", a, b, parent="pc"))
    p.append(edge("e_cx1_fp", "cx1", "c_fp", parent="pc", exit_xy=(0.5, 1), entry_xy=(0.5, 0)))
    p.append(edge("e_cx2_fd", "cx2", "c_fd", parent="pc", exit_xy=(0.5, 1), entry_xy=(0.5, 0)))

    # System
    p.append(cell("s1", "Принять заказ", 110, 40, 150, 50, TASK_S, "ps"))
    p.append(cell("s2", "DRAFT → резерв →\nAWAITING_PAYMENT", 330, 35, 190, 60, TASK_S, "ps"))
    p.append(cell("s3", "Запрос списания", 590, 40, 150, 50, TASK_S, "ps"))
    p.append(cell("sx", "", 830, 45, 44, 44, GW, "ps"))
    p.append(cell("s4", "PAID,\nуведомить флориста", 970, 35, 160, 60, TASK_S, "ps"))
    p.append(cell("s5", "READY → ASSIGNED", 1220, 40, 160, 50, TASK_S, "ps"))
    p.append(cell("s6", "Назначить курьера", 1460, 40, 150, 50, TASK_S, "ps"))
    p.append(cell("s_fail", "PAYMENT_FAILED,\nснять резерв", 770, 170, 160, 55, TASK_S, "ps"))
    p.append(cell("s_dok", "DELIVERED", 1460, 170, 120, 40, TASK_S, "ps"))
    p.append(cell("s_df", "FAILED_DELIVERY", 1620, 170, 140, 40, TASK_S, "ps"))
    p.append(cell("ts1", "успех", 890, 25, 50, 18, LAB, "ps"))
    p.append(cell("ts2", "отказ", 710, 105, 55, 20, LAB, "ps"))

    for a, b in [("s1", "s2"), ("s2", "s3"), ("s3", "sx"), ("sx", "s4"), ("s4", "s5"), ("s5", "s6")]:
        p.append(edge(f"es_{a}_{b}", a, b, parent="ps"))
    p.append(edge("es_fail", "sx", "s_fail", parent="ps", exit_xy=(0.5, 1), entry_xy=(0.5, 0)))

    # Pay
    p.append(cell("pay1", "Списание", 590, 40, 150, 45, TASK_S, "pp"))
    p.append(cell("px", "", 830, 45, 44, 44, GW, "pp"))
    p.append(cell("pay_ok", "Успех", 970, 25, 100, 40, TASK, "pp"))
    p.append(cell("pay_no", "Отказ", 970, 90, 100, 40, TASK, "pp"))
    p.append(cell("tp1", "успех", 890, 20, 50, 18, LAB, "pp"))
    p.append(cell("tp2", "отказ", 890, 95, 50, 18, LAB, "pp"))
    p.append(edge("ep1", "pay1", "px", parent="pp"))
    p.append(edge("ep2", "px", "pay_ok", parent="pp", exit_xy=(1, 0.3), entry_xy=(0, 0.5)))
    p.append(edge("ep3", "px", "pay_no", parent="pp", exit_xy=(1, 0.7), entry_xy=(0, 0.5)))

    # Florist / Courier
    p.append(cell("f1", "Сборка ASSEMBLING → READY", 970, 35, 220, 50, TASK_U, "pf"))
    p.append(cell("k1", "IN_DELIVERY", 1220, 40, 140, 45, TASK_U, "pk"))
    p.append(cell("kx", "", 1440, 45, 44, 44, GW, "pk"))
    p.append(cell("k_ok", "Вручение", 1560, 20, 100, 40, TASK_U, "pk"))
    p.append(cell("k_no", "Срыв", 1560, 90, 100, 40, TASK_U, "pk"))
    p.append(cell("tk1", "да", 1495, 15, 35, 16, LAB, "pk"))
    p.append(cell("tk2", "нет", 1495, 95, 35, 16, LAB, "pk"))
    p.append(edge("ek1", "k1", "kx", parent="pk"))
    p.append(edge("ek2", "kx", "k_ok", parent="pk", exit_xy=(1, 0.3), entry_xy=(0, 0.5)))
    p.append(edge("ek3", "kx", "k_no", parent="pk", exit_xy=(1, 0.7), entry_xy=(0, 0.5)))

    # Message flows — labels ONLY in gutters (y: 220, 560, 820, 1020)
    def msg(mid, src, tgt, label, lx, ly, **kw):
        p.append(edge(mid, src, tgt, parent="1", dashed=True, **kw))
        if label:
            p.append(cell(f"lm_{mid}", label, lx, ly, 140, 20, LAB, "1"))

    msg("m1", "c1", "s1", "заказ", 200, 220, exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    msg("m2", "s3", "pay1", "запрос оплаты", 610, 560, exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    msg("m3", "pay_ok", "sx", "успех списания", 900, 560,
        exit_xy=(0.5, 0), entry_xy=(0.5, 1), points=[(1060, 580), (852, 580)])
    msg("m4", "pay_no", "sx", "отказ списания", 700, 580,
        exit_xy=(0, 0.5), entry_xy=(0.5, 1), points=[(760, 745), (760, 580), (852, 580)])
    msg("m5", "s4", "cx1", "подтверждение", 780, 230,
        exit_xy=(0.3, 0), entry_xy=(0.5, 1), points=[(1050, 240), (650, 240)])
    msg("m6", "s_fail", "cx1", "отказ оплаты", 540, 250,
        exit_xy=(0.2, 0), entry_xy=(0.5, 1), points=[(830, 255), (650, 255)])
    msg("m7", "s4", "f1", "сборка", 1020, 820, exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    msg("m8", "f1", "s5", "READY", 1240, 820,
        exit_xy=(1, 0.5), entry_xy=(0.5, 1), points=[(1240, 940), (1340, 940), (1340, 550)])
    msg("m9", "s6", "k1", "курьеру", 1500, 1020, exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    msg("m10", "k_ok", "s_dok", "вручено", 1580, 1020,
        exit_xy=(0.5, 0), entry_xy=(1, 0.5), points=[(1610, 1030), (1580, 1030), (1580, 480)])
    msg("m11", "k_no", "s_df", "срыв", 1680, 1040,
        exit_xy=(0.5, 0), entry_xy=(1, 0.5), points=[(1610, 1060), (1690, 1060), (1690, 480)])
    msg("m12", "s_dok", "cx2", "доставлено", 1300, 230,
        exit_xy=(0.5, 0), entry_xy=(0.5, 1), points=[(1560, 240), (1240, 240)])
    msg("m13", "s_df", "cx2", "срыв доставки", 1400, 255,
        exit_xy=(0.3, 0), entry_xy=(0.5, 1), points=[(1700, 260), (1240, 260)])

    xml = f"""<mxfile host="app.diagrams.net" agent="studies2026-rgr" version="22.1.0">
  <diagram id="bpmn" name="BPMN">
    <mxGraphModel dx="1600" dy="1000" grid="1" gridSize="10" page="1" pageScale="1" pageWidth="1800" pageHeight="1300" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
{"".join(p)}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(xml, encoding="utf-8")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
