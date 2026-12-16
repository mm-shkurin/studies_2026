const pptxgen = require("pptxgenjs");
const path = require("path");

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";
pres.author = "ФИТ-242";
pres.title = "Практикум по программированию — ДЗ: вариант 5 Avatar";
pres.subject = "Выступление 5–7 мин";

const IMG = {
  title: path.join(__dirname, "img", "01_title.jpeg"),
  pain: path.join(__dirname, "img", "02_pain.jpeg"),
  height: path.join(__dirname, "img", "03_height.jpeg"),
  weight: path.join(__dirname, "img", "04_weight_age.jpeg"),
  closing: path.join(__dirname, "img", "05_closing.jpeg"),
  shap: path.join(__dirname, "img", "06_shap.png"),
};

// Golden-hour canyon palette (matches Appa / rock / mist images)
const C = {
  dark: "2A2118", // canyon shadow
  dark2: "3F3428", // warm brown panel
  cream: "F6F0E6", // sand / mist cream
  card: "EBE3D4", // warm sand card
  text: "1C1712", // warm ink
  muted: "6E6256", // taupe
  accent: "D4A04A", // golden-hour amber
  accent2: "A67B5B", // terracotta rock
  white: "FFFFFF",
  soft: "EDE4D4", // warm highlight on dark
};

function addFooter(slide, n, total = 10) {
  slide.addText(`${n} / ${total}`, {
    x: 8.7,
    y: 5.25,
    w: 1.0,
    h: 0.25,
    fontSize: 10,
    fontFace: "Calibri",
    color: C.muted,
    align: "right",
    margin: 0,
    isTextBox: true,
  });
}

function card(slide, x, y, w, h, fill = C.card) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x,
    y,
    w,
    h,
    fill: { color: fill },
    rectRadius: 0.08,
  });
}

// ========== SLIDE 1: Title ==========
{
  const s = pres.addSlide();
  s.addImage({ path: IMG.title, x: 0, y: 0, w: 10, h: 5.625 });
  // no half-slide darken — text on bright sky uses warm ink + soft shadow
  const titleShadow = {
    type: "outer",
    color: "F6F0E6",
    blur: 6,
    offset: 0,
    opacity: 0.85,
  };
  s.addText("Практикум по программированию", {
    x: 0.55,
    y: 1.55,
    w: 4.6,
    h: 0.35,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.muted,
    margin: 0,
    isTextBox: true,
    shadow: { ...titleShadow },
  });
  s.addText("Вариант 5. Аватар:\nлегенда об Аанге", {
    x: 0.55,
    y: 2.0,
    w: 4.6,
    h: 1.2,
    fontSize: 30,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
    shadow: { ...titleShadow, blur: 8 },
  });
  s.addText("Спицкая Марина  ·  Шатилов Иван  ·  Шкурин Михаил", {
    x: 0.55,
    y: 3.5,
    w: 4.6,
    h: 0.4,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.text,
    margin: 0,
    isTextBox: true,
    shadow: { ...titleShadow },
  });
  s.addNotes(
    "Мы команда по варианту «Аватар». Расскажем, какую задачу решали за семестр, с чем столкнулись в данных и к чему пришли."
  );
}

// ========== SLIDE 2: Problem ==========
{
  const s = pres.addSlide();
  s.addImage({ path: IMG.pain, x: 4.2, y: 0, w: 5.8, h: 5.625 });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 4.6,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 4.35,
    y: 0,
    w: 0.45,
    h: 5.625,
    fill: { color: C.cream, transparency: 35 },
  });

  s.addText("Проблема", {
    x: 0.4,
    y: 0.4,
    w: 3.9,
    h: 0.3,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Возраст бизона нельзя измерить — он улетает", {
    x: 0.4,
    y: 0.8,
    w: 3.9,
    h: 1.1,
    fontSize: 22,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  const problems = [
    { t: "Стая найдена", d: "Дикие бизоны держатся от людей" },
    { t: "Прибор сгорел", d: "Точный возраст не снять" },
    { t: "Вес ≈ возраст", d: "Вес тоже неудобно измерить" },
  ];
  problems.forEach((p, i) => {
    const y = 2.15 + i * 0.85;
    card(s, 0.4, y, 3.9, 0.75);
    s.addText(p.t, {
      x: 0.55,
      y: y + 0.1,
      w: 3.6,
      h: 0.28,
      fontSize: 14,
      fontFace: "Calibri",
      bold: true,
      color: C.text,
      margin: 0,
      isTextBox: true,
    });
    s.addText(p.d, {
      x: 0.55,
      y: y + 0.38,
      w: 3.6,
      h: 0.28,
      fontSize: 12,
      fontFace: "Calibri",
      color: C.muted,
      margin: 0,
      isTextBox: true,
    });
  });
  addFooter(s, 2);
  s.addNotes(
    "Проблема: возраст бизонов вживую почти не измерить — стая дикая и улетает. Вес считают полезным прокси возраста, но и его снять трудно. Нужна модель по характеристикам — в том числе через схему вес→возраст."
  );
}

// ========== SLIDE 3: ML task ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addText("Постановка ML", {
    x: 0.5,
    y: 0.35,
    w: 9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Регрессия Age: предсказать возраст бизона", {
    x: 0.5,
    y: 0.7,
    w: 9,
    h: 0.5,
    fontSize: 26,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.5, 1.4, 4.3, 3.4);
  s.addText("Входы", {
    x: 0.75,
    y: 1.6,
    w: 3.8,
    h: 0.35,
    fontSize: 16,
    fontFace: "Calibri",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });
  [
    "Type — исторические / дикие / прирученные",
    "Length, Diameter, Height — размеры",
    "Whole_weight — общий вес",
    "Цель: Age (годы)",
  ].forEach((t, i) => {
    s.addText(t, {
      x: 0.75,
      y: 2.1 + i * 0.55,
      w: 3.8,
      h: 0.45,
      fontSize: 14,
      fontFace: "Calibri",
      color: C.text,
      bullet: true,
      margin: 0,
      isTextBox: true,
    });
  });

  card(s, 5.1, 1.4, 4.4, 1.5, C.dark);
  s.addText("Ставка A — прямая", {
    x: 5.35,
    y: 1.55,
    w: 3.9,
    h: 0.35,
    fontSize: 15,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("признаки  →  Age", {
    x: 5.35,
    y: 2.05,
    w: 3.9,
    h: 0.5,
    fontSize: 20,
    fontFace: "Cambria",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });

  card(s, 5.1, 3.15, 4.4, 1.65, C.dark2);
  s.addText("Ставка B — двухэтапная", {
    x: 5.35,
    y: 3.3,
    w: 3.9,
    h: 0.35,
    fontSize: 15,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("признаки → вес → Age", {
    x: 5.35,
    y: 3.8,
    w: 3.9,
    h: 0.5,
    fontSize: 20,
    fontFace: "Cambria",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });
  addFooter(s, 3);
  s.addNotes(
    "Формально это регрессия возраста. МЕМО намекает сравнить прямую модель и схему «сначала вес, потом возраст»."
  );
}

// ========== SLIDE 4: Preprocessing ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addText("ЛР 1–2 · предобработка", {
    x: 0.5,
    y: 0.3,
    w: 9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Данные живые: пропуски и категории", {
    x: 0.5,
    y: 0.6,
    w: 9,
    h: 0.45,
    fontSize: 26,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  const steps = [
    { n: "01", t: "Train / test сначала", d: "Статистики только на train — без утечки" },
    { n: "02", t: "NaN в Age", d: "Строки с пропуском цели удалили" },
    { n: "03", t: "Median по KL", d: "Length / Diameter / Height — median лучше mean" },
    { n: "04", t: "One-Hot Type", d: "Равнозначные категории, handle_unknown=ignore" },
  ];
  steps.forEach((st, i) => {
    const y = 1.25 + i * 0.95;
    card(s, 0.5, y, 9.0, 0.85);
    s.addText(st.n, {
      x: 0.7,
      y: y + 0.2,
      w: 0.7,
      h: 0.45,
      fontSize: 22,
      fontFace: "Cambria",
      bold: true,
      color: C.accent,
      margin: 0,
      isTextBox: true,
    });
    s.addText(st.t, {
      x: 1.6,
      y: y + 0.12,
      w: 7.5,
      h: 0.32,
      fontSize: 16,
      fontFace: "Calibri",
      bold: true,
      color: C.text,
      margin: 0,
      isTextBox: true,
    });
    s.addText(st.d, {
      x: 1.6,
      y: y + 0.42,
      w: 7.5,
      h: 0.3,
      fontSize: 13,
      fontFace: "Calibri",
      color: C.muted,
      margin: 0,
      isTextBox: true,
    });
  });
  addFooter(s, 4);
  s.addNotes(
    "Сначала делим выборку, потом статистики только на train. Median по KL. Type — One-Hot."
  );
}

// ========== SLIDE 5: Height / outliers ==========
{
  const s = pres.addSlide();
  s.addImage({ path: IMG.height, x: 4.5, y: 0, w: 5.5, h: 5.625 });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 4.85,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 4.55,
    y: 0,
    w: 0.4,
    h: 5.625,
    fill: { color: C.cream, transparency: 40 },
  });

  s.addText("ЛР 3 · выбросы и аномалии", {
    x: 0.4,
    y: 0.3,
    w: 4.2,
    h: 0.28,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Height = 113 при медиане ≈ 10.\nУдалять?", {
    x: 0.4,
    y: 0.65,
    w: 4.2,
    h: 0.95,
    fontSize: 22,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.4, 1.8, 4.2, 1.45);
  s.addText("Выбросы: IQR ∩ Z-score", {
    x: 0.55,
    y: 1.95,
    w: 3.9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Удалили 39 train / 13 test.\nТолько IQR — оставили.", {
    x: 0.55,
    y: 2.35,
    w: 3.9,
    h: 0.7,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.muted,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.4, 3.45, 4.2, 1.45, C.dark);
  s.addText("Аномалии: IForest ∩ OCSVM", {
    x: 0.55,
    y: 3.6,
    w: 3.9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("UMAP + только пересечение.\nМетоды спорят → объект остаётся.", {
    x: 0.55,
    y: 4.0,
    w: 3.9,
    h: 0.7,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });
  addFooter(s, 5);
  s.addNotes(
    "Height 113 при медиане ~10. Удаляем только пересечение методов — одного недостаточно."
  );
}

// ========== SLIDE 6: Features ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addText("ЛР 4 · признаки и baseline", {
    x: 0.5,
    y: 0.3,
    w: 9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Новые признаки без формул из МЕМО", {
    x: 0.5,
    y: 0.6,
    w: 9,
    h: 0.45,
    fontSize: 26,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.5, 1.25, 9.0, 1.5, C.dark);
  s.addText(
    "ratios: length/diam, length/height, diam/height\ndensity_proxy = Whole_weight / (Length × Diameter × Height)",
    {
      x: 0.75,
      y: 1.45,
      w: 8.5,
      h: 1.1,
      fontSize: 18,
      fontFace: "Calibri",
      color: C.white,
      margin: 0,
      isTextBox: true,
    }
  );

  [
    { t: "Corr < 0.9", d: "Diameter оставили при сильной связи с Length" },
    { t: "1 скалер", d: "StandardScaler только на continuous (ЛР 4)" },
    { t: "Dummy", d: "mean Age — нижняя планка качества" },
  ].forEach((b, i) => {
    const x = 0.5 + i * 3.1;
    card(s, x, 3.05, 2.95, 1.75);
    s.addText(b.t, {
      x: x + 0.2,
      y: 3.25,
      w: 2.55,
      h: 0.4,
      fontSize: 18,
      fontFace: "Calibri",
      bold: true,
      color: C.accent2,
      margin: 0,
      isTextBox: true,
    });
    s.addText(b.d, {
      x: x + 0.2,
      y: 3.75,
      w: 2.55,
      h: 0.8,
      fontSize: 13,
      fontFace: "Calibri",
      color: C.text,
      margin: 0,
      isTextBox: true,
    });
  });
  addFooter(s, 6);
  s.addNotes(
    "Собрали ratios и density_proxy. Diameter не выкинули. Dummy — нижняя планка."
  );
}

// ========== SLIDE 7: Models ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addText("ЛР 5 · выбор моделей", {
    x: 0.5,
    y: 0.3,
    w: 9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Три семейства + четыре масштаба", {
    x: 0.5,
    y: 0.6,
    w: 9,
    h: 0.45,
    fontSize: 26,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  [
    { name: "ElasticNet", why: "Линейные связи + L1/L2" },
    { name: "Random Forest", why: "Нелинейности и взаимодействия" },
    { name: "CatBoost", why: "Сильный табличный бустинг" },
  ].forEach((m, i) => {
    const x = 0.5 + i * 3.1;
    card(s, x, 1.25, 2.95, 1.7, C.dark);
    s.addText(m.name, {
      x: x + 0.2,
      y: 1.5,
      w: 2.55,
      h: 0.5,
      fontSize: 18,
      fontFace: "Calibri",
      bold: true,
      color: C.accent,
      margin: 0,
      isTextBox: true,
    });
    s.addText(m.why, {
      x: x + 0.2,
      y: 2.15,
      w: 2.55,
      h: 0.5,
      fontSize: 14,
      fontFace: "Calibri",
      color: C.white,
      margin: 0,
      isTextBox: true,
    });
  });

  card(s, 0.5, 3.2, 9.0, 1.7);
  s.addText(
    [
      {
        text: "Метрики: RMSE — primary для Optuna; MAE — «ошибка в годах»",
        options: { breakLine: true },
      },
      {
        text: "Данные: raw · Standard · MinMax · Robust",
        options: { breakLine: true },
      },
      {
        text: "Подбор: Optuna + 5-fold CV на train",
        options: { breakLine: false },
      },
    ],
    {
      x: 0.75,
      y: 3.45,
      w: 8.5,
      h: 1.3,
      fontSize: 16,
      fontFace: "Calibri",
      color: C.text,
      paraSpaceAfter: 8,
      margin: 0,
      isTextBox: true,
    }
  );
  addFooter(s, 7);
  s.addNotes(
    "Пул: ElasticNet, RF, CatBoost. Primary RMSE. Четыре scale. Optuna + CV."
  );
}

// ========== SLIDE 8: Direct vs two-stage + weight image ==========
{
  const s = pres.addSlide();
  s.addImage({ path: IMG.weight, x: 5.35, y: 0, w: 4.65, h: 5.625 });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 5.6,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 5.35,
    y: 0,
    w: 0.4,
    h: 5.625,
    fill: { color: C.cream, transparency: 45 },
  });

  s.addText("Кульминация", {
    x: 0.4,
    y: 0.3,
    w: 4.9,
    h: 0.28,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Прямая vs двухэтапная", {
    x: 0.4,
    y: 0.65,
    w: 4.9,
    h: 0.45,
    fontSize: 24,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.4, 1.3, 4.9, 1.2);
  s.addText("Прямая: все признаки → Age", {
    x: 0.55,
    y: 1.5,
    w: 4.6,
    h: 0.35,
    fontSize: 15,
    fontFace: "Calibri",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });
  s.addText("включая вес и density", {
    x: 0.55,
    y: 1.95,
    w: 4.6,
    h: 0.3,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.muted,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.4, 2.7, 4.9, 1.35);
  s.addText("Двухэтапная: размеры → вес → Age", {
    x: 0.55,
    y: 2.9,
    w: 4.6,
    h: 0.35,
    fontSize: 15,
    fontFace: "Calibri",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });
  s.addText("на тесте — предсказанный ŵ, не истинный", {
    x: 0.55,
    y: 3.35,
    w: 4.6,
    h: 0.4,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.muted,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.4, 4.25, 4.9, 0.95, C.dark);
  s.addText("Победитель: прямая CatBoost + Standard", {
    x: 0.55,
    y: 4.35,
    w: 4.6,
    h: 0.28,
    fontSize: 13,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Test RMSE 2.62 vs Dummy 3.11  ·  двухэтапная хуже", {
    x: 0.55,
    y: 4.7,
    w: 4.6,
    h: 0.3,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });
  addFooter(s, 8);
  s.addNotes(
    "Победила прямая схема: CatBoost + StandardScaler. CV RMSE ≈ 2.48, test ≈ 2.62 против Dummy 3.11. Двухэтапная на CV хуже (~2.50 e2e)."
  );
}

// ========== SLIDE 9: SHAP ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  s.addText("Интерпретация", {
    x: 0.5,
    y: 0.3,
    w: 9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Почему модель так думает — SHAP", {
    x: 0.5,
    y: 0.55,
    w: 9,
    h: 0.5,
    fontSize: 24,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  // chart below title (gap ≥ 0.15")
  card(s, 0.4, 1.25, 6.15, 3.75, C.white);
  s.addImage({
    path: IMG.shap,
    x: 0.5,
    y: 1.35,
    w: 5.95,
    h: 3.5,
  });

  card(s, 6.8, 1.25, 2.8, 3.75);
  [
    "Топ: Whole_weight",
    "далее ratios и Height",
    "розовый = высокое значение",
    "вправо = Age выше",
    "как у Аанга: вес → возраст",
  ].forEach((t, i) => {
    s.addText(t, {
      x: 7.0,
      y: 1.55 + i * 0.55,
      w: 2.45,
      h: 0.45,
      fontSize: 13,
      fontFace: "Calibri",
      color: C.text,
      bullet: true,
      margin: 0,
      isTextBox: true,
    });
  });
  addFooter(s, 9);
  s.addNotes(
    "По SHAP главные драйверы — Whole_weight, length_diam_ratio, Height. Это близко к интуиции Аанга про вес и размеры."
  );
}

// ========== SLIDE 10: Closing ==========
{
  const s = pres.addSlide();
  s.addImage({ path: IMG.closing, x: 0, y: 0, w: 10, h: 5.625 });
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.dark, transparency: 42 },
  });

  s.addText("Что нового узнали", {
    x: 0.6,
    y: 0.55,
    w: 8.5,
    h: 0.55,
    fontSize: 30,
    fontFace: "Cambria",
    bold: true,
    color: C.white,
    margin: 0,
    isTextBox: true,
  });

  [
    "Fit и статистики — только на train, иначе утечка",
    "Выбросы/аномалии удалять пересечением методов",
    "Признаки можно изобретать — проверять corr и смыслом",
    "Двухэтапная схема легко «чита́ет», если подставить истинный вес",
  ].forEach((t, i) => {
    const y = 1.4 + i * 0.7;
    s.addShape(pres.shapes.OVAL, {
      x: 0.7,
      y: y + 0.05,
      w: 0.32,
      h: 0.32,
      fill: { color: C.accent },
    });
    s.addText(String(i + 1), {
      x: 0.7,
      y: y + 0.07,
      w: 0.32,
      h: 0.28,
      fontSize: 12,
      fontFace: "Calibri",
      bold: true,
      color: C.dark,
      align: "center",
      margin: 0,
      isTextBox: true,
    });
    s.addText(t, {
      x: 1.2,
      y: y,
      w: 8.0,
      h: 0.45,
      fontSize: 15,
      fontFace: "Calibri",
      color: C.white,
      margin: 0,
      isTextBox: true,
    });
  });

  s.addText("Спасибо · вопросы", {
    x: 0.6,
    y: 4.55,
    w: 8.5,
    h: 0.35,
    fontSize: 15,
    fontFace: "Calibri",
    color: C.soft,
    margin: 0,
    isTextBox: true,
  });
  s.addNotes("Главные уроки семестра. Спасибо, готовы к вопросам.");
}

const out = path.join(__dirname, "dz_avatar_fit242.pptx");
pres.writeFile({ fileName: out }).then(() => {
  console.log("Wrote", out);
});
