"""Landscape 16:9 PDF with Gemini images (mirrors pptx before paper redesign)."""
from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

OUT = Path(__file__).with_name("dz_avatar_fit242.pdf")
IMG = Path(__file__).with_name("img")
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


def panel(c, x, y, w, h, col, alpha=1.0):
    c.saveState()
    if alpha < 1:
        c.setFillColor(Color(col.red, col.green, col.blue, alpha=alpha))
    else:
        c.setFillColor(col)
    c.rect(x, y, w, h, fill=1, stroke=0)
    c.restoreState()


def main():
    c = canvas.Canvas(str(OUT), pagesize=(W, H))
    c.setTitle("Практикум по программированию — ДЗ: вариант 5 Avatar")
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
    bg_img(c, "02_pain.jpeg")
    panel(c, 0, 0, 4.6 * inch, H, CREAM)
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
        panel(c, 0.4 * inch, y, 3.8 * inch, 0.8 * inch, CARD)
        c.setFillColor(TEXT)
        c.setFont(FONT_B, 12)
        c.drawString(0.55 * inch, y + 0.45 * inch, t)
        c.setFillColor(MUTED)
        c.setFont(FONT, 10)
        c.drawString(0.55 * inch, y + 0.2 * inch, d)
    c.showPage()

    # 3 ML
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 12)
    c.drawString(0.5 * inch, H - 0.55 * inch, "Постановка ML")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 22)
    c.drawString(0.5 * inch, H - 1.1 * inch, "Регрессия Age")
    for i, line in enumerate(
        [
            "Входы: Type, Length, Diameter, Height, Whole_weight",
            "A: признаки → Age",
            "B: признаки → вес → Age",
        ]
    ):
        y = H - 2.1 * inch - i * 0.9 * inch
        panel(c, 0.5 * inch, y, 9 * inch, 0.75 * inch, CARD)
        c.setFillColor(TEXT)
        c.setFont(FONT, 13)
        c.drawString(0.75 * inch, y + 0.3 * inch, line)
    c.showPage()

    # 4 prep
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 20)
    c.drawString(0.5 * inch, H - 0.9 * inch, "ЛР 1–2: предобработка")
    for i, line in enumerate(
        [
            "01  Train/test сначала",
            "02  NaN в Age удалили",
            "03  Median по KL",
            "04  One-Hot Type",
        ]
    ):
        y = H - 1.9 * inch - i * 0.8 * inch
        panel(c, 0.5 * inch, y, 9 * inch, 0.7 * inch, CARD)
        c.setFillColor(TEXT)
        c.setFont(FONT, 13)
        c.drawString(0.75 * inch, y + 0.28 * inch, line)
    c.showPage()

    # 5 height
    bg_img(c, "03_height.jpeg")
    panel(c, 0, 0, 4.85 * inch, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.4 * inch, H - 0.5 * inch, "ЛР 3 · выбросы")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 15)
    c.drawString(0.4 * inch, H - 1.05 * inch, "Height=113 при медиане≈10")
    panel(c, 0.4 * inch, 2.7 * inch, 4.2 * inch, 1.3 * inch, CARD)
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 12)
    c.drawString(0.55 * inch, 3.7 * inch, "IQR ∩ Z → 39/13 удалили")
    c.setFillColor(MUTED)
    c.setFont(FONT, 11)
    c.drawString(0.55 * inch, 3.35 * inch, "Только IQR — оставили")
    panel(c, 0.4 * inch, 1.1 * inch, 4.2 * inch, 1.3 * inch, DARK)
    c.setFillColor(ACCENT)
    c.setFont(FONT_B, 12)
    c.drawString(0.55 * inch, 2.05 * inch, "IForest ∩ OCSVM + UMAP")
    c.setFillColor(white)
    c.setFont(FONT, 11)
    c.drawString(0.55 * inch, 1.65 * inch, "Спорят → объект остаётся")
    c.showPage()

    # 6 features
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.45 * inch, "ЛР 4 · признаки и baseline")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 20)
    c.drawString(0.5 * inch, H - 0.9 * inch, "Новые признаки без формул из МЕМО")
    panel(c, 0.5 * inch, 3.15 * inch, 9 * inch, 1.35 * inch, DARK)
    c.setFillColor(white)
    c.setFont(FONT, 12)
    c.drawString(0.75 * inch, 4.1 * inch, "ratios: length/diam, length/height, diam/height")
    c.drawString(0.75 * inch, 3.55 * inch, "density_proxy = Whole_weight / (Length x Diameter x Height)")
    for i, (t, d) in enumerate(
        [
            ("Corr < 0.9", "Diameter оставили"),
            ("1 скалер", "StandardScaler continuous"),
            ("Dummy", "mean Age — нижняя планка"),
        ]
    ):
        x = 0.5 * inch + i * 3.1 * inch
        panel(c, x, 1.1 * inch, 2.95 * inch, 1.7 * inch, CARD)
        c.setFillColor(ACCENT2)
        c.setFont(FONT_B, 13)
        c.drawString(x + 0.2 * inch, 2.4 * inch, t)
        c.setFillColor(TEXT)
        c.setFont(FONT, 11)
        c.drawString(x + 0.2 * inch, 2.0 * inch, d)
    c.showPage()

    # 7 models — full layout (was nearly blank in PDF)
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.45 * inch, "ЛР 5 · выбор моделей")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 22)
    c.drawString(0.5 * inch, H - 0.95 * inch, "Три семейства + четыре масштаба")
    for i, (name, why) in enumerate(
        [
            ("ElasticNet", "Линейные связи + L1/L2"),
            ("Random Forest", "Нелинейности и взаимодействия"),
            ("CatBoost", "Сильный табличный бустинг"),
        ]
    ):
        x = 0.5 * inch + i * 3.1 * inch
        panel(c, x, 2.85 * inch, 2.95 * inch, 1.55 * inch, DARK)
        c.setFillColor(ACCENT)
        c.setFont(FONT_B, 14)
        c.drawString(x + 0.2 * inch, 4.05 * inch, name)
        c.setFillColor(white)
        c.setFont(FONT, 11)
        c.drawString(x + 0.2 * inch, 3.5 * inch, why)
    panel(c, 0.5 * inch, 0.85 * inch, 9 * inch, 1.7 * inch, CARD)
    c.setFillColor(TEXT)
    c.setFont(FONT, 13)
    c.drawString(0.75 * inch, 2.15 * inch, "Метрики: RMSE — primary для Optuna; MAE — ошибка в годах")
    c.drawString(0.75 * inch, 1.7 * inch, "Данные: raw · Standard · MinMax · Robust")
    c.drawString(0.75 * inch, 1.25 * inch, "Подбор: Optuna + 5-fold CV на train")
    c.showPage()

    # 8 weight + winner
    bg_img(c, "04_weight_age.jpeg")
    panel(c, 0, 0, 5.5 * inch, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.4 * inch, H - 0.5 * inch, "Кульминация")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 18)
    c.drawString(0.4 * inch, H - 1.0 * inch, "Прямая vs двухэтапная")
    panel(c, 0.4 * inch, 3.2 * inch, 4.8 * inch, 1.1 * inch, CARD)
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 12)
    c.drawString(0.55 * inch, 4.0 * inch, "Прямая: признаки → Age")
    panel(c, 0.4 * inch, 1.9 * inch, 4.8 * inch, 1.1 * inch, CARD)
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 12)
    c.drawString(0.55 * inch, 2.7 * inch, "Двухэтапная: → вес → Age (ŵ)")
    panel(c, 0.4 * inch, 0.65 * inch, 4.8 * inch, 1.05 * inch, DARK)
    c.setFillColor(ACCENT)
    c.setFont(FONT_B, 11)
    c.drawString(0.55 * inch, 1.4 * inch, "Победитель: прямая CatBoost + Standard")
    c.setFillColor(white)
    c.setFont(FONT, 10)
    c.drawString(0.55 * inch, 1.0 * inch, "Test RMSE 2.62 vs Dummy 3.11")
    c.showPage()

    # 9 SHAP with beeswarm screenshot
    panel(c, 0, 0, W, H, CREAM)
    c.setFillColor(ACCENT2)
    c.setFont(FONT_B, 11)
    c.drawString(0.5 * inch, H - 0.4 * inch, "Интерпретация")
    c.setFillColor(TEXT)
    c.setFont(FONT_B, 20)
    c.drawString(0.5 * inch, H - 0.85 * inch, "Почему модель так думает — SHAP")
    # chart starts below title
    panel(c, 0.4 * inch, 0.55 * inch, 6.15 * inch, 3.85 * inch, white)
    c.drawImage(
        str(IMG / "06_shap.png"),
        0.5 * inch,
        0.7 * inch,
        width=5.95 * inch,
        height=3.55 * inch,
        preserveAspectRatio=True,
        anchor="c",
    )
    panel(c, 6.8 * inch, 0.55 * inch, 2.8 * inch, 3.85 * inch, CARD)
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
