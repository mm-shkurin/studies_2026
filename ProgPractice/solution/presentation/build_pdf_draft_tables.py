"""Landscape 16:9 PDF draft with sample data tables (mirrors draft pptx)."""
from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

OUT = Path(__file__).with_name("dz_avatar_fit242_draft_tables.pdf")
IMG = Path(__file__).with_name("img")
ROUND = IMG / "draft_round"
W, H = 10 * inch, 5.625 * inch

# Golden-hour canyon palette (matches Appa / rock / mist images)
DARK = HexColor("#2A2118")
CREAM = HexColor("#F6F0E6")
TEXT = HexColor("#1C1712")
ACCENT = HexColor("#D4A04A")
ACCENT2 = HexColor("#A67B5B")
SOFT = HexColor("#EDE4D4")
MUTED = HexColor("#6E6256")
CARD = HexColor("#EBE3D4")
DARK2 = HexColor("#3F3428")
BORDER = HexColor("#C9BBA6")
WARN = HexColor("#F3E0C2")

# Even spacing scale (inches ≈ 8px grid): r=0.08, rLg=0.16; pad mirrors radius
R = 0.08 * inch
R_LG = 0.16 * inch
PAD = 0.08 * inch
PAD_LG = 0.16 * inch
GAP = 0.16 * inch

FONT, FONT_B = "Helvetica", "Helvetica-Bold"
for name, path in [
    ("Arial", r"C:\Windows\Fonts\arial.ttf"),
    ("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"),
]:
    if Path(path).exists():
        try:
            pdfmetrics.registerFont(TTFont(name, path))
            FONT, FONT_B = "Arial", "Arial-Bold"
        except Exception:
            pass


def bg_img(c, name):
    c.drawImage(
        str(IMG / name),
        0,
        0,
        width=W,
        height=H,
        preserveAspectRatio=True,
        anchor="c",
    )


def panel(c, x, y, w, h, col, alpha=1.0, radius=0):
    c.saveState()
    if alpha < 1:
        c.setFillColor(Color(col.red, col.green, col.blue, alpha=alpha))
    else:
        c.setFillColor(col)
    if radius:
        c.roundRect(x, y, w, h, radius, fill=1, stroke=0)
    else:
        c.rect(x, y, w, h, fill=1, stroke=0)
    c.restoreState()


def rounded_img(c, name, x, y, w, h, from_round=True):
    src = ROUND / name if from_round else IMG / name
    c.drawImage(
        str(src),
        x,
        y,
        width=w,
        height=h,
        preserveAspectRatio=True,
        anchor="c",
        mask="auto",
    )


def draw_table(c, x, y, col_w, rows, row_h=0.36 * inch, warn_rows=None):
    """Rounded card + inset rows. y = top of outer card."""
    warn_rows = warn_rows or set()
    n_cols = len(col_w)
    inner_w = sum(col_w)
    total_w = inner_w + 2 * PAD
    n_rows = len(rows)
    total_h = n_rows * row_h + 2 * PAD
    outer_bottom = y - total_h

    # outer rounded card
    c.setFillColor(white)
    c.setStrokeColor(BORDER)
    c.setLineWidth(2)
    c.roundRect(x, outer_bottom, total_w, total_h, R, fill=1, stroke=1)

    top = y - PAD
    ix = x + PAD
    for ri, row in enumerate(rows):
        yy = top - (ri + 1) * row_h
        if ri == 0:
            fill, fg, font = DARK, CREAM, FONT_B
        elif ri in warn_rows:
            fill, fg, font = WARN, TEXT, FONT_B
        elif ri % 2 == 0:
            fill, fg, font = SOFT, TEXT, FONT
        else:
            fill, fg, font = white, TEXT, FONT
        panel(c, ix, yy, inner_w, row_h, fill)
        c.setStrokeColor(BORDER)
        c.setLineWidth(1)
        c.rect(ix, yy, inner_w, row_h, fill=0, stroke=1)
        cx = ix
        fs = 9 if n_cols > 5 else 10
        for ci in range(n_cols):
            c.line(cx, yy, cx, yy + row_h)
            c.setFillColor(fg)
            c.setFont(font, fs)
            text = str(row[ci])
            tw = c.stringWidth(text, font, fs)
            c.drawString(cx + (col_w[ci] - tw) / 2, yy + 0.1 * inch, text)
            cx += col_w[ci]
        c.line(ix + inner_w, yy, ix + inner_w, yy + row_h)
    return total_h


def main():
    c = canvas.Canvas(str(OUT), pagesize=(W, H))
    c.setTitle("Практикум — ДЗ Avatar (DRAFT: sample tables)")
    c.setAuthor("ФИТ-242")

    # 1 title — full image, no half darken
    bg_img(c, "01_title.jpeg")
    c.setFillColor(MUTED)
    c.setFont(FONT, 12)
    c.drawString(0.55 * inch, H - 1.7 * inch, "Практикум по программированию")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 26)
    c.drawString(0.55 * inch, H - 2.3 * inch, "Вариант 5. Аватар:")
    c.drawString(0.55 * inch, H - 2.75 * inch, "легенда об Аанге")
    c.setFont(FONT, 11)
    c.drawString(0.55 * inch, H - 3.5 * inch, "Спицкая · Шатилов · Шкурин")
    c.showPage()

    # 2 pain
    panel(c, 0, 0, W, H, CREAM)
    rounded_img(
        c,
        "02_pain.png",
        4.2 * inch + PAD_LG,
        PAD_LG,
        5.8 * inch - 2 * PAD_LG,
        H - 2 * PAD_LG,
    )
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.4 * inch, H - 0.55 * inch, "Проблема")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 16)
    c.drawString(0.4 * inch, H - 1.05 * inch, "Возраст нельзя измерить —")
    c.drawString(0.4 * inch, H - 1.4 * inch, "бизон улетает")
    for i, (t, d) in enumerate(
        [
            ("Стая найдена", "Дикие бизоны держатся от людей"),
            ("Прибор сгорел", "Точный возраст не снять"),
            ("Вес ≈ возраст", "Вес тоже неудобно измерить"),
        ]
    ):
        y = H - 2.4 * inch - i * 0.95 * inch
        panel(c, 0.4 * inch, y, 3.8 * inch, 0.8 * inch, CARD, radius=R)
        c.setFillColor(TEXT)
        c.setFont(FONT_B, 12)
        c.drawString(0.55 * inch, y + 0.45 * inch, t)
        c.setFillColor(MUTED)
        c.setFont(FONT, 10)
        c.drawString(0.55 * inch, y + 0.2 * inch, d)
    c.showPage()

    # 3 ML + sample rows
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.4 * inch, "Постановка ML")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 20)
    c.drawString(0.5 * inch, H - 0.85 * inch, "Регрессия Age: предсказать возраст бизона")
    panel(c, 0.5 * inch, H - 2.85 * inch, 4.3 * inch, 1.7 * inch, CARD)
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 12)
    c.drawString(0.7 * inch, H - 1.4 * inch, "Входы → цель Age")
    c.setFillColor(MUTED)
    c.setFont(FONT, 11)
    c.drawString(0.7 * inch, H - 1.85 * inch, "Type · Length · Diameter · Height · Weight")
    c.drawString(0.7 * inch, H - 2.2 * inch, "Цель: Age (годы)")
    panel(c, 5.1 * inch, H - 2.85 * inch, 2.1 * inch, 1.7 * inch, DARK)
    c.setFillColor(ACCENT)
    c.setFont(FONT_B, 11)
    c.drawString(5.25 * inch, H - 1.4 * inch, "A — прямая")
    c.setFillColor(white)
    c.setFont(FONT_B, 14)
    c.drawString(5.25 * inch, H - 2.0 * inch, "признаки → Age")
    panel(c, 7.4 * inch, H - 2.85 * inch, 2.1 * inch, 1.7 * inch, DARK2)
    c.setFillColor(ACCENT)
    c.setFont(FONT_B, 11)
    c.drawString(7.55 * inch, H - 1.4 * inch, "B — 2 этапа")
    c.setFillColor(white)
    c.setFont(FONT_B, 14)
    c.drawString(7.55 * inch, H - 2.0 * inch, "→ вес → Age")
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 10)
    c.drawString(0.5 * inch, H - 3.2 * inch, "Пример строк (df.head, lab1/lab5)")
    draw_table(
        c,
        0.5 * inch,
        H - 3.35 * inch,
        [1.7 * inch, 1.4 * inch, 1.4 * inch, 1.4 * inch, 1.55 * inch, 1.55 * inch],
        [
            ["Type", "Length", "Diam.", "Height", "Weight", "Age"],
            ["ист.", "22.75", "18.25", "9.5", "514", "15"],
            ["ист.", "17.50", "13.25", "9.0", "225.5", "7"],
            ["прируч.", "26.50", "21.00", "13.5", "677", "9"],
        ],
        row_h=0.38 * inch,
    )
    c.showPage()

    # 4 prep + NaN examples
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.35 * inch, "ЛР 1–2 · предобработка")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 20)
    c.drawString(0.5 * inch, H - 0.8 * inch, "Данные живые: пропуски и категории")
    steps4 = [
        ("01", "Train / test сначала", "Статистики только на train"),
        ("02", "NaN в Age", "Строки без цели удалили"),
        ("03", "Median по KL", "размеры: median > mean"),
        ("04", "One-Hot Type", "handle_unknown=ignore"),
    ]
    for i, (n, t, d) in enumerate(steps4):
        x = 0.5 * inch + (i % 2) * 4.6 * inch
        y = H - 2.0 * inch - (i // 2) * 1.05 * inch
        panel(c, x, y, 4.4 * inch, 0.9 * inch, CARD)
        c.setFillColor(ACCENT)
        c.setFont(FONT_B, 16)
        c.drawString(x + 0.15 * inch, y + 0.35 * inch, n)
        c.setFillColor(TEXT)
        c.setFont(FONT_B, 12)
        c.drawString(x + 0.8 * inch, y + 0.5 * inch, t)
        c.setFillColor(MUTED)
        c.setFont(FONT, 10)
        c.drawString(x + 0.8 * inch, y + 0.2 * inch, d)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 10)
    c.drawString(0.5 * inch, H - 3.35 * inch, "Примеры «дырок» (сырой CSV)")
    draw_table(
        c,
        0.5 * inch,
        H - 3.5 * inch,
        [1.7 * inch, 1.4 * inch, 1.4 * inch, 1.4 * inch, 1.55 * inch, 1.55 * inch],
        [
            ["Type", "Length", "Diam.", "Height", "Weight", "Age"],
            ["дикие", "NaN", "12.75", "NaN", "205", "7"],
            ["ист.", "28.75", "21.25", "NaN", "863.5", "NaN"],
        ],
        row_h=0.38 * inch,
        warn_rows={1, 2},
    )
    c.showPage()

    # 5 height + comparison table (left col clears image by GAP)
    panel(c, 0, 0, W, H, CREAM)
    L5, img5x = 0.35 * inch, 5.1 * inch
    W5 = img5x - GAP - L5
    rounded_img(c, "03_height.png", img5x, PAD_LG, W - img5x - PAD_LG, H - 2 * PAD_LG)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 10)
    c.drawString(L5, H - 0.35 * inch, "ЛР 3 · выбросы и аномалии")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 15)
    c.drawString(L5, H - 0.8 * inch, "Height = 113 при")
    c.drawString(L5, H - 1.1 * inch, "медиане ≈ 10. Удалять?")
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 9)
    c.drawString(L5, H - 1.45 * inch, "Норма vs выброс (CSV)")
    # col widths scaled into W5 - 2*PAD (draw_table adds PAD around)
    inner5 = W5 - 2 * PAD
    raw_cols = [0.55, 0.7, 0.7, 0.75, 0.8, 0.8]
    s5 = sum(raw_cols)
    cols5 = [inner5 * (v / s5) for v in raw_cols]
    t5h = draw_table(
        c,
        L5,
        H - 1.55 * inch,
        cols5,
        [
            ["", "L", "D", "H", "W", "Age"],
            ["ок", "22.8", "18.3", "9.5", "514", "15"],
            ["!", "22.8", "—", "113", "594", "8"],
        ],
        row_h=0.32 * inch,
        warn_rows={2},
    )
    y5 = H - 1.55 * inch - t5h - GAP
    panel(c, L5, y5 - 0.95 * inch, W5, 0.95 * inch, CARD, radius=R)
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 11)
    c.drawString(L5 + PAD, y5 - 0.35 * inch, "Выбросы: IQR ∩ Z-score")
    c.setFillColor(MUTED)
    c.setFont(FONT, 10)
    c.drawString(L5 + PAD, y5 - 0.65 * inch, "Удалили 39 train / 13 test")
    y5b = y5 - 0.95 * inch - PAD
    panel(c, L5, y5b - 0.95 * inch, W5, 0.95 * inch, DARK, radius=R)
    c.setFillColor(ACCENT)
    c.setFont(FONT_B, 11)
    c.drawString(L5 + PAD, y5b - 0.35 * inch, "Аномалии: IForest ∩ OCSVM")
    c.setFillColor(white)
    c.setFont(FONT, 10)
    c.drawString(L5 + PAD, y5b - 0.65 * inch, "UMAP + пересечение. Спорят → оставляем")
    c.showPage()

    # 6 features + corr with Age
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.35 * inch, "ЛР 4 · признаки и baseline")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 18)
    c.drawString(0.5 * inch, H - 0.75 * inch, "Новые признаки без формул из МЕМО")
    panel(c, 0.5 * inch, H - 2.25 * inch, 5.4 * inch, 1.25 * inch, DARK)
    c.setFillColor(white)
    c.setFont(FONT, 11)
    c.drawString(0.7 * inch, H - 1.25 * inch, "ratios: length/diam, length/height, diam/height")
    c.drawString(0.7 * inch, H - 1.65 * inch, "density_proxy = Whole_weight / (L x D x H)")
    for i, (t, d) in enumerate([("Corr < 0.9", "Diameter оставили"), ("Dummy", "mean Age ≈ 10")]):
        x = 6.1 * inch + i * 1.85 * inch
        panel(c, x, H - 2.25 * inch, 1.75 * inch, 1.25 * inch, CARD)
        c.setFillColor(ACCENT2)
        c.setFont(FONT_B, 11)
        c.drawString(x + 0.12 * inch, H - 1.25 * inch, t)
        c.setFillColor(TEXT)
        c.setFont(FONT, 10)
        c.drawString(x + 0.12 * inch, H - 1.7 * inch, d)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 10)
    c.drawString(0.5 * inch, H - 2.55 * inch, "Корреляция с Age (train, lab5)")
    draw_table(
        c,
        0.5 * inch,
        H - 2.7 * inch,
        [2.4 * inch, 1.6 * inch, 5.0 * inch],
        [
            ["Признак", "corr(Age)", "смысл"],
            ["Height", "0.55", "размер → возраст"],
            ["Whole_weight", "0.53", "вес ≈ прокси"],
            ["Diameter", "0.53", "оставили (<0.9)"],
            ["Length", "0.50", "базовый размер"],
            ["density_proxy", "0.09", "слабая линейно"],
        ],
        row_h=0.36 * inch,
        warn_rows={5},
    )
    c.showPage()

    # 7 models + CV leaderboard
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.35 * inch, "ЛР 5 · выбор моделей")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 18)
    c.drawString(0.5 * inch, H - 0.75 * inch, "Три семейства + четыре масштаба")
    for i, (name, why) in enumerate(
        [
            ("ElasticNet", "линейное + L1/L2"),
            ("Random Forest", "нелинейности"),
            ("CatBoost", "табличный бустинг"),
        ]
    ):
        x = 0.5 * inch + i * 3.1 * inch
        panel(c, x, H - 2.15 * inch, 2.95 * inch, 1.1 * inch, DARK)
        c.setFillColor(ACCENT)
        c.setFont(FONT_B, 13)
        c.drawString(x + 0.2 * inch, H - 1.25 * inch, name)
        c.setFillColor(white)
        c.setFont(FONT, 11)
        c.drawString(x + 0.2 * inch, H - 1.7 * inch, why)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 10)
    c.drawString(0.5 * inch, H - 2.5 * inch, "Лучший CV RMSE по семейству (direct) · Dummy — планка")
    draw_table(
        c,
        0.5 * inch,
        H - 2.65 * inch,
        [3.2 * inch, 2.8 * inch, 3.0 * inch],
        [
            ["Модель", "лучший scale", "CV RMSE"],
            ["CatBoost", "Standard", "2.48"],
            ["Random Forest", "Standard", "2.49"],
            ["ElasticNet", "Standard", "2.55"],
            ["Dummy (test)", "—", "3.11"],
        ],
        row_h=0.4 * inch,
        warn_rows={1},
    )
    c.setFillColor(MUTED)
    c.setFont(FONT, 10)
    c.drawString(0.5 * inch, 0.45 * inch, "RMSE — primary Optuna · raw / Standard / MinMax / Robust · 5-fold CV")
    c.showPage()

    # 8 weight + horizontal RMSE bars
    panel(c, 0, 0, W, H, CREAM)
    rounded_img(
        c,
        "04_weight_age.png",
        5.35 * inch + PAD_LG,
        PAD_LG,
        4.65 * inch - 2 * PAD_LG,
        H - 2 * PAD_LG,
    )
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.35 * inch, H - 0.4 * inch, "Кульминация")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 18)
    c.drawString(0.35 * inch, H - 0.85 * inch, "Прямая vs двухэтапная")
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 10)
    c.drawString(0.35 * inch, H - 1.25 * inch, "Test RMSE (меньше = лучше)")
    bar_max = 4.6 * inch
    rmse_max = 3.2
    for label, v, fill, y_top in [
        ("Dummy", 3.11, MUTED, H - 1.55 * inch),
        ("Прямая", 2.62, ACCENT, H - 2.55 * inch),
        ("2-этап e2e", 2.60, ACCENT2, H - 3.55 * inch),
    ]:
        c.setFillColor(TEXT)
        c.setFont(FONT_B, 12)
        c.drawString(0.35 * inch, y_top, label)
        track_y = y_top - 0.55 * inch
        panel(c, 0.35 * inch, track_y, bar_max, 0.38 * inch, CARD, radius=R)
        bw = max(0.35 * inch, (v / rmse_max) * bar_max)
        panel(c, 0.35 * inch, track_y, bw, 0.38 * inch, fill, radius=R)
        c.setFillColor(white)
        c.setFont(FONT_B, 11)
        c.drawString(0.45 * inch, track_y + 0.12 * inch, f"{v:.2f}")
    panel(c, 0.35 * inch, 0.35 * inch, 5.0 * inch, 0.85 * inch, DARK, radius=R)
    c.setFillColor(ACCENT)
    c.setFont(FONT_B, 10)
    c.drawString(0.5 * inch, 0.9 * inch, "Победитель по CV: прямая CatBoost + Standard")
    c.setFillColor(white)
    c.setFont(FONT, 9)
    c.drawString(0.5 * inch, 0.55 * inch, "CV 2.48 vs 2-этап 2.50 · на test e2e чуть лучше — выбор по CV")
    c.showPage()

    # 9 SHAP with beeswarm screenshot
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.4 * inch, "Интерпретация")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 20)
    c.drawString(0.5 * inch, H - 0.85 * inch, "Почему модель так думает — SHAP")
    panel(c, 0.4 * inch, 0.55 * inch, 6.15 * inch, 3.85 * inch, white, radius=R_LG)
    rounded_img(
        c,
        "06_shap.png",
        0.4 * inch + PAD_LG,
        0.55 * inch + PAD_LG,
        6.15 * inch - 2 * PAD_LG,
        3.85 * inch - 2 * PAD_LG,
    )
    panel(c, 6.8 * inch, 0.55 * inch, 2.8 * inch, 3.85 * inch, CARD, radius=R_LG)
    c.setFillColor(TEXT)
    c.setFont(FONT, 11)
    for i, tip in enumerate(
        [
            "Топ: Whole_weight",
            "далее ratios и Height",
            "розовый = высокое",
            "вправо = Age выше",
            "как у Аанга: вес",
        ]
    ):
        c.drawString(7.0 * inch, 3.9 * inch - i * 0.45 * inch, "-  " + tip)
    c.showPage()

    # 10 closing
    bg_img(c, "05_closing.jpeg")
    panel(c, 0, 0, W, H, DARK, 0.58)
    c.setFillColor(white)
    c.setFont(FONT_B, 26)
    c.drawString(0.6 * inch, H - 1.0 * inch, "Что нового узнали")
    for i, t in enumerate(
        [
            "Fit только на train",
            "Удалять пересечением методов",
            "Признаки проверять corr/смыслом",
            "Не подставлять истинный вес в цепочку",
        ]
    ):
        c.setFillColor(ACCENT)
        c.circle(0.85 * inch, H - 1.9 * inch - i * 0.65 * inch, 0.14 * inch, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont(FONT, 13)
        c.drawString(1.2 * inch, H - 1.95 * inch - i * 0.65 * inch, t)
    c.setFillColor(SOFT)
    c.setFont(FONT, 12)
    c.drawString(0.6 * inch, 0.55 * inch, "Спасибо · вопросы")
    c.showPage()

    c.save()
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
