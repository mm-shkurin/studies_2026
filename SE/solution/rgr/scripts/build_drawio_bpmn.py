#!/usr/bin/env python3
"""Build a draw.io (.drawio) BPMN diagram for flower-delivery RGR and keep source editable."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "diagrams" / "drawio" / "01_bpmn_order_delivery.drawio"


def cell(cid: str, value: str, style: str, parent: str, x: float, y: float, w: float, h: float, vertex=1) -> str:
    return (
        f'<mxCell id="{cid}" value="{escape(value)}" style="{style}" vertex="{vertex}" parent="{parent}">'
        f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/>'
        f"</mxCell>"
    )


def edge(cid: str, style: str, parent: str, source: str, target: str, value: str = "") -> str:
    return (
        f'<mxCell id="{cid}" value="{escape(value)}" style="{style}" edge="1" parent="{parent}" '
        f'source="{source}" target="{target}">'
        f'<mxGeometry relative="1" as="geometry"/>'
        f"</mxCell>"
    )


def main() -> None:
    pool = "shape=mxgraph.bpmn.pool;horizontal=1;startSize=40;fillColor=#ffffff;strokeColor=#000000;fontStyle=1;html=1;"
    lane = "shape=mxgraph.bpmn.lane;horizontal=1;startSize=30;fillColor=#f5f5f5;strokeColor=#000000;html=1;"
    start = "shape=mxgraph.bpmn.event;html=1;perimeter=ellipsePerimeter;outlineConnect=0;aspect=fixed;outline=standard;symbol=general;strokeColor=#000000;fillColor=#ffffff;"
    end_ok = "shape=mxgraph.bpmn.event;html=1;perimeter=ellipsePerimeter;outlineConnect=0;aspect=fixed;outline=end;symbol=general;strokeColor=#000000;fillColor=#ffffff;"
    end_term = "shape=mxgraph.bpmn.event;html=1;perimeter=ellipsePerimeter;outlineConnect=0;aspect=fixed;outline=terminate;symbol=general;strokeColor=#000000;fillColor=#ffffff;"
    task = "shape=mxgraph.bpmn.task;html=1;outlineConnect=0;whiteSpace=wrap;strokeColor=#000000;fillColor=#ffffff;verticalAlign=middle;"
    service = "shape=mxgraph.bpmn.task;html=1;outlineConnect=0;whiteSpace=wrap;strokeColor=#000000;fillColor=#dae8fc;verticalAlign=middle;taskMarker=service;"
    user = "shape=mxgraph.bpmn.task;html=1;outlineConnect=0;whiteSpace=wrap;strokeColor=#000000;fillColor=#fff2cc;verticalAlign=middle;taskMarker=user;"
    xor_g = "shape=mxgraph.bpmn.gateway2;html=1;outlineConnect=0;verticalLabelPosition=bottom;verticalAlign=top;perimeter=rhombusPerimeter;outline=exclusiveGw;symbol=exclusiveGw;strokeColor=#000000;fillColor=#ffffff;"
    msg = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#000000;endArrow=block;endFill=1;"
    mflow = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#000000;dashed=1;dashPattern=8 8;endArrow=open;endFill=0;"

    parts: list[str] = [
        '<mxfile host="app.diagrams.net" agent="studies2026-rgr" version="22.1.0">',
        '<diagram id="bpmn1" name="Оформление-оплата-сборка-доставка">',
        '<mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1600" pageHeight="1100" math="0" shadow="0">',
        "<root>",
        '<mxCell id="0"/>',
        '<mxCell id="1" parent="0"/>',
        # Pools
        cell("p_client", "Клиент", pool, "1", 40, 40, 1480, 160),
        cell("p_sys", "Система доставки", pool, "1", 40, 220, 1480, 280),
        cell("p_pay", "Платёжный провайдер", pool, "1", 40, 520, 1480, 120),
        cell("p_flor", "Флорист", pool, "1", 40, 660, 1480, 120),
        cell("p_cour", "Курьер", pool, "1", 40, 800, 1480, 140),
        # Client lane content
        cell("c_start", "", start, "p_client", 80, 60, 40, 40),
        cell("c_order", "Оформить заказ", user, "p_client", 160, 50, 120, 60),
        cell("c_wait_pay", "Ожидать результат оплаты", task, "p_client", 360, 50, 140, 60),
        cell("c_xor_pay", "", xor_g, "p_client", 540, 55, 50, 50),
        cell("c_ok_pay", "Оплата подтверждена", task, "p_client", 640, 50, 130, 60),
        cell("c_wait_del", "Ожидать итог доставки", task, "p_client", 820, 50, 140, 60),
        cell("c_xor_del", "", xor_g, "p_client", 1000, 55, 50, 50),
        cell("c_end_ok", "Доставлено", end_ok, "p_client", 1100, 60, 40, 40),
        cell("c_end_fail_pay", "Отказ оплаты", end_term, "p_client", 540, 120, 40, 40),
        cell("c_end_fail_del", "Срыв доставки", end_term, "p_client", 1000, 120, 40, 40),
        # System
        cell("s_recv", "Принять заказ", service, "p_sys", 160, 40, 120, 55),
        cell("s_draft", "DRAFT → резерв → AWAITING_PAYMENT", service, "p_sys", 320, 40, 180, 55),
        cell("s_req_pay", "Запрос списания", service, "p_sys", 540, 40, 120, 55),
        cell("s_xor_pay", "", xor_g, "p_sys", 700, 45, 50, 50),
        cell("s_paid", "PAID, уведомить флориста", service, "p_sys", 800, 40, 150, 55),
        cell("s_ready", "READY → ASSIGNED", service, "p_sys", 1000, 40, 130, 55),
        cell("s_assign", "Назначить курьера", service, "p_sys", 1160, 40, 120, 55),
        cell("s_fail_pay", "PAYMENT_FAILED, снять резерв", service, "p_sys", 700, 140, 170, 55),
        cell("s_del_ok", "DELIVERED", service, "p_sys", 1160, 140, 100, 50),
        cell("s_del_fail", "FAILED_DELIVERY", service, "p_sys", 1280, 140, 120, 50),
        # Pay
        cell("pay_recv", "Списание", service, "p_pay", 540, 35, 120, 50),
        cell("pay_xor", "", xor_g, "p_pay", 700, 40, 50, 50),
        cell("pay_ok", "Успех", task, "p_pay", 800, 35, 90, 50),
        cell("pay_no", "Отказ", task, "p_pay", 800, 90, 90, 40),
        # Florist
        cell("f_asm", "Сборка ASSEMBLING → READY", user, "p_flor", 800, 35, 180, 55),
        # Courier
        cell("k_go", "IN_DELIVERY", user, "p_cour", 1160, 30, 110, 50),
        cell("k_xor", "", xor_g, "p_cour", 1300, 35, 50, 50),
        cell("k_ok", "Вручение", user, "p_cour", 1380, 20, 90, 40),
        cell("k_no", "Срыв", user, "p_cour", 1380, 70, 90, 40),
    ]

    # Sequence edges inside pools
    seq = [
        ("e1", "p_client", "c_start", "c_order"),
        ("e2", "p_client", "c_order", "c_wait_pay"),
        ("e3", "p_client", "c_wait_pay", "c_xor_pay"),
        ("e4", "p_client", "c_xor_pay", "c_ok_pay", "успех"),
        ("e5", "p_client", "c_xor_pay", "c_end_fail_pay", "отказ"),
        ("e6", "p_client", "c_ok_pay", "c_wait_del"),
        ("e7", "p_client", "c_wait_del", "c_xor_del"),
        ("e8", "p_client", "c_xor_del", "c_end_ok", "доставлено"),
        ("e9", "p_client", "c_xor_del", "c_end_fail_del", "срыв"),
        ("e10", "p_sys", "s_recv", "s_draft"),
        ("e11", "p_sys", "s_draft", "s_req_pay"),
        ("e12", "p_sys", "s_req_pay", "s_xor_pay"),
        ("e13", "p_sys", "s_xor_pay", "s_paid", "успех"),
        ("e14", "p_sys", "s_xor_pay", "s_fail_pay", "отказ"),
        ("e15", "p_sys", "s_paid", "s_ready"),
        ("e16", "p_sys", "s_ready", "s_assign"),
        ("e17", "p_pay", "pay_recv", "pay_xor"),
        ("e18", "p_pay", "pay_xor", "pay_ok", "успех"),
        ("e19", "p_pay", "pay_xor", "pay_no", "отказ"),
        ("e20", "p_cour", "k_go", "k_xor"),
        ("e21", "p_cour", "k_xor", "k_ok", "да"),
        ("e22", "p_cour", "k_xor", "k_no", "нет"),
    ]
    for item in seq:
        if len(item) == 4:
            cid, parent, src, tgt = item
            parts.append(edge(cid, msg, parent, src, tgt))
        else:
            cid, parent, src, tgt, val = item
            parts.append(edge(cid, msg, parent, src, tgt, val))

    # Message flows between pools (parent = 1)
    mflows = [
        ("m1", "c_order", "s_recv", "заказ"),
        ("m2", "s_req_pay", "pay_recv", "запрос оплаты"),
        ("m3", "pay_ok", "s_xor_pay", "успех списания"),
        ("m4", "pay_no", "s_xor_pay", "отказ списания"),
        ("m5", "s_paid", "c_xor_pay", "подтверждение оплаты"),
        ("m6", "s_fail_pay", "c_xor_pay", "отказ оплаты"),
        ("m7", "s_paid", "f_asm", "задание на сборку"),
        ("m8", "f_asm", "s_ready", "READY"),
        ("m9", "s_assign", "k_go", "задание курьеру"),
        ("m10", "k_ok", "s_del_ok", "вручено"),
        ("m11", "k_no", "s_del_fail", "срыв"),
        ("m12", "s_del_ok", "c_xor_del", "доставлено"),
        ("m13", "s_del_fail", "c_xor_del", "срыв доставки"),
    ]
    for cid, src, tgt, val in mflows:
        parts.append(edge(cid, mflow, "1", src, tgt, val))

    parts.extend(["</root>", "</mxGraphModel>", "</diagram>", "</mxfile>"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
