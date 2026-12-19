const pptxgen = require("pptxgenjs");
const path = require("path");

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";
pres.author = "ФИТ-242";
pres.title = "Практикум — ДЗ Avatar (DRAFT: sample tables)";
pres.subject = "Черновик с таблицами из датасета — исходный pptx не трогаем";

const ROUND = path.join(__dirname, "img", "draft_round");
const IMG = {
  title: path.join(__dirname, "img", "01_title.jpeg"),
  pain: path.join(ROUND, "02_pain.png"),
  height: path.join(ROUND, "03_height.png"),
  weight: path.join(ROUND, "04_weight_age.png"),
  closing: path.join(__dirname, "img", "05_closing.jpeg"),
  shap: path.join(ROUND, "06_shap.png"),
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
  line: "C9BBA6",
};

/**
 * Even spacing scale (inches ≈ 8px grid @ 96dpi):
 * r=0.08 (8), rLg=0.16 (16); pad mirrors radius.
 */
const S = {
  r: 0.08,
  rLg: 0.16,
  pad: 0.08,
  padLg: 0.16,
  gap: 0.16,
  borderPt: 2,
  rowH: 0.36,
};

const imgShadow = {
  type: "outer",
  color: "2A2118",
  blur: 8,
  offset: 2,
  opacity: 0.16,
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

function card(slide, x, y, w, h, fill = C.card, radius = S.r) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x,
    y,
    w,
    h,
    fill: { color: fill },
    rectRadius: radius,
  });
}

/** Side / inset photo with pre-rounded PNG + soft shadow */
function roundedImage(slide, imgPath, x, y, w, h) {
  slide.addImage({
    path: imgPath,
    x,
    y,
    w,
    h,
    shadow: imgShadow,
  });
}

/** Sample rows from lab5/lab1 head + Height=113 (05_avatar.csv) */
const TBL = {
  border: [
    { pt: S.borderPt, color: C.line },
    { pt: S.borderPt, color: C.line },
    { pt: S.borderPt, color: C.line },
    { pt: S.borderPt, color: C.line },
  ],
  borderSoft: [
    { pt: 1, color: C.line },
    { pt: 1, color: C.line },
    { pt: 1, color: C.line },
    { pt: 1, color: C.line },
  ],
  header: {
    fill: { color: C.dark },
    color: C.cream,
    bold: true,
    align: "center",
    valign: "middle",
    fontFace: "Calibri",
    fontSize: 10,
    margin: S.pad / 2,
  },
  cell: {
    fill: { color: C.white },
    color: C.text,
    align: "center",
    valign: "middle",
    fontFace: "Calibri",
    fontSize: 11,
    margin: S.pad / 2,
  },
  cellAlt: {
    fill: { color: C.soft },
    color: C.text,
    align: "center",
    valign: "middle",
    fontFace: "Calibri",
    fontSize: 11,
    margin: S.pad / 2,
  },
  warn: {
    fill: { color: "F3E0C2" },
    color: C.text,
    align: "center",
    valign: "middle",
    fontFace: "Calibri",
    fontSize: 11,
    bold: true,
    margin: S.pad / 2,
  },
};

function hdr(labels) {
  return labels.map((t) => ({ text: t, options: { ...TBL.header } }));
}
function row(vals, style = TBL.cell) {
  return vals.map((t) => ({ text: String(t), options: { ...style } }));
}

/** Table inside rounded card; pad = S.pad, radius = S.r (even scale) */
function roundedTable(slide, rows, { x, y, w, colW, rowH = S.rowH }) {
  const pad = S.pad;
  const innerW = w - 2 * pad;
  const sum = colW.reduce((a, b) => a + b, 0);
  const scaled = colW.map((c) => (c / sum) * innerW);
  const h = rows.length * rowH + 2 * pad;
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x,
    y,
    w,
    h,
    fill: { color: C.white },
    line: { color: C.line, width: S.borderPt },
    rectRadius: S.r,
    shadow: {
      type: "outer",
      color: "2A2118",
      blur: 6,
      offset: 1,
      opacity: 0.1,
    },
  });
  slide.addTable(rows, {
    x: x + pad,
    y: y + pad,
    w: innerW,
    colW: scaled,
    rowH,
    border: TBL.borderSoft,
    fontFace: "Calibri",
    fontSize: 11,
    color: C.text,
    align: "center",
    valign: "middle",
  });
  return h;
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
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  roundedImage(s, IMG.pain, 4.2 + S.padLg, S.padLg, 5.8 - 2 * S.padLg, 5.625 - 2 * S.padLg);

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

// ========== SLIDE 3: ML task + sample rows ==========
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
    y: 0.25,
    w: 9,
    h: 0.28,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Регрессия Age: предсказать возраст бизона", {
    x: 0.5,
    y: 0.52,
    w: 9,
    h: 0.4,
    fontSize: 24,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.5, 1.05, 4.3, 1.85);
  s.addText("Входы → цель Age", {
    x: 0.7,
    y: 1.15,
    w: 3.9,
    h: 0.3,
    fontSize: 14,
    fontFace: "Calibri",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });
  s.addText(
    "Type · Length · Diameter · Height · Whole_weight\nЦель: Age (годы)",
    {
      x: 0.7,
      y: 1.55,
      w: 3.9,
      h: 1.1,
      fontSize: 13,
      fontFace: "Calibri",
      color: C.muted,
      margin: 0,
      isTextBox: true,
    }
  );

  card(s, 5.1, 1.05, 2.1, 1.85, C.dark);
  s.addText("A — прямая", {
    x: 5.25,
    y: 1.25,
    w: 1.8,
    h: 0.35,
    fontSize: 13,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("признаки\n→ Age", {
    x: 5.25,
    y: 1.7,
    w: 1.8,
    h: 0.8,
    fontSize: 16,
    fontFace: "Cambria",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });

  card(s, 7.4, 1.05, 2.1, 1.85, C.dark2);
  s.addText("B — 2 этапа", {
    x: 7.55,
    y: 1.25,
    w: 1.8,
    h: 0.35,
    fontSize: 13,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("→ вес\n→ Age", {
    x: 7.55,
    y: 1.7,
    w: 1.8,
    h: 0.8,
    fontSize: 16,
    fontFace: "Cambria",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });

  s.addText("Пример строк (df.head, lab1/lab5)", {
    x: 0.5,
    y: 3.1,
    w: 9,
    h: 0.28,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });

  // rows 0–2 from 05_avatar.csv / notebook head
  roundedTable(
    s,
    [
      hdr(["Type", "Length", "Diam.", "Height", "Weight", "Age"]),
      row(["ист.", "22.75", "18.25", "9.5", "514", "15"], TBL.cell),
      row(["ист.", "17.50", "13.25", "9.0", "225.5", "7"], TBL.cellAlt),
      row(["прируч.", "26.50", "21.00", "13.5", "677", "9"], TBL.cell),
    ],
    { x: 0.5, y: 3.4, w: 9.0, colW: [1.7, 1.4, 1.4, 1.4, 1.55, 1.55] }
  );
  addFooter(s, 3);
  s.addNotes(
    "Формально регрессия возраста. Таблица — первые строки датасета. Сравниваем прямую модель и схему «вес → возраст»."
  );
}

// ========== SLIDE 4: Preprocessing + NaN examples ==========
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
    y: 0.22,
    w: 9,
    h: 0.26,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Данные живые: пропуски и категории", {
    x: 0.5,
    y: 0.48,
    w: 9,
    h: 0.38,
    fontSize: 24,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  const steps = [
    { n: "01", t: "Train / test сначала", d: "Статистики только на train" },
    { n: "02", t: "NaN в Age", d: "Строки без цели удалили" },
    { n: "03", t: "Median по KL", d: "размеры: median > mean" },
    { n: "04", t: "One-Hot Type", d: "handle_unknown=ignore" },
  ];
  steps.forEach((st, i) => {
    const x = 0.5 + (i % 2) * 4.6;
    const y = 1.0 + Math.floor(i / 2) * 1.05;
    card(s, x, y, 4.4, 0.95);
    s.addText(st.n, {
      x: x + 0.15,
      y: y + 0.22,
      w: 0.55,
      h: 0.45,
      fontSize: 18,
      fontFace: "Cambria",
      bold: true,
      color: C.accent,
      margin: 0,
      isTextBox: true,
    });
    s.addText(st.t, {
      x: x + 0.8,
      y: y + 0.15,
      w: 3.4,
      h: 0.3,
      fontSize: 14,
      fontFace: "Calibri",
      bold: true,
      color: C.text,
      margin: 0,
      isTextBox: true,
    });
    s.addText(st.d, {
      x: x + 0.8,
      y: y + 0.48,
      w: 3.4,
      h: 0.3,
      fontSize: 12,
      fontFace: "Calibri",
      color: C.muted,
      margin: 0,
      isTextBox: true,
    });
  });

  s.addText("Примеры «дырок» (сырой CSV)", {
    x: 0.5,
    y: 3.2,
    w: 9,
    h: 0.28,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });

  // row 4 (NaN sizes) + row 29 (NaN Age) from dataset
  roundedTable(
    s,
    [
      hdr(["Type", "Length", "Diam.", "Height", "Weight", "Age"]),
      row(["дикие", "NaN", "12.75", "NaN", "205", "7"], TBL.warn),
      row(["ист.", "28.75", "21.25", "NaN", "863.5", "NaN"], TBL.warn),
    ],
    { x: 0.5, y: 3.5, w: 9.0, colW: [1.7, 1.4, 1.4, 1.4, 1.55, 1.55] }
  );
  addFooter(s, 4);
  s.addNotes(
    "Сначала делим выборку. Age с NaN — удаляем строку. Размеры — median по KL. В таблице — реальные дырки из CSV."
  );
}

// ========== SLIDE 5: Height / outliers + comparison table ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  // left column stops before image with S.gap clearance
  const L5 = 0.35;
  const img5x = 5.1;
  const W5 = img5x - S.gap - L5; // ~4.59
  roundedImage(s, IMG.height, img5x, S.padLg, 10 - img5x - S.padLg, 5.625 - 2 * S.padLg);

  s.addText("ЛР 3 · выбросы и аномалии", {
    x: L5,
    y: 0.2,
    w: W5,
    h: 0.26,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Height = 113 при\nмедиане ≈ 10. Удалять?", {
    x: L5,
    y: 0.48,
    w: W5,
    h: 0.75,
    fontSize: 18,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  s.addText("Норма vs выброс (CSV)", {
    x: L5,
    y: 1.3,
    w: W5,
    h: 0.25,
    fontSize: 11,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });

  // normal row 0 vs Height=113 (index 2051)
  const t5h = roundedTable(
    s,
    [
      hdr(["", "L", "D", "H", "W", "Age"]),
      row(["ок", "22.8", "18.3", "9.5", "514", "15"], TBL.cell),
      row(["!", "22.8", "—", "113", "594", "8"], TBL.warn),
    ],
    { x: L5, y: 1.55, w: W5, colW: [0.55, 0.7, 0.7, 0.75, 0.8, 0.8], rowH: 0.32 }
  );
  const y5cards = 1.55 + t5h + S.gap;

  card(s, L5, y5cards, W5, 0.95);
  s.addText("Выбросы: IQR ∩ Z-score", {
    x: L5 + S.pad,
    y: y5cards + S.pad,
    w: W5 - 2 * S.pad,
    h: 0.28,
    fontSize: 13,
    fontFace: "Calibri",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Удалили 39 train / 13 test. Только IQR — оставили.", {
    x: L5 + S.pad,
    y: y5cards + 0.4,
    w: W5 - 2 * S.pad,
    h: 0.4,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.muted,
    margin: 0,
    isTextBox: true,
  });

  const y5b = y5cards + 0.95 + S.pad;
  card(s, L5, y5b, W5, 0.95, C.dark);
  s.addText("Аномалии: IForest ∩ OCSVM", {
    x: L5 + S.pad,
    y: y5b + S.pad,
    w: W5 - 2 * S.pad,
    h: 0.28,
    fontSize: 13,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("UMAP + пересечение. Спорят → оставляем.", {
    x: L5 + S.pad,
    y: y5b + 0.4,
    w: W5 - 2 * S.pad,
    h: 0.4,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });
  addFooter(s, 5);
  s.addNotes(
    "Height 113 при медиане ~10 — реальная строка CSV. Удаляем только пересечение методов."
  );
}

// ========== SLIDE 6: Features + corr with Age ==========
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
    y: 0.22,
    w: 9,
    h: 0.26,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Новые признаки без формул из МЕМО", {
    x: 0.5,
    y: 0.48,
    w: 9,
    h: 0.4,
    fontSize: 24,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  card(s, 0.5, 1.0, 5.4, 1.35, C.dark);
  s.addText(
    "ratios: length/diam, length/height, diam/height\ndensity_proxy = Whole_weight / (L × D × H)",
    {
      x: 0.7,
      y: 1.2,
      w: 5.0,
      h: 0.95,
      fontSize: 15,
      fontFace: "Calibri",
      color: C.white,
      margin: 0,
      isTextBox: true,
    }
  );

  [
    { t: "Corr < 0.9", d: "Diameter оставили" },
    { t: "Dummy", d: "mean Age ≈ 10" },
  ].forEach((b, i) => {
    const x = 6.1 + i * 1.85;
    card(s, x, 1.0, 1.75, 1.35);
    s.addText(b.t, {
      x: x + 0.1,
      y: 1.15,
      w: 1.55,
      h: 0.4,
      fontSize: 13,
      fontFace: "Calibri",
      bold: true,
      color: C.accent2,
      margin: 0,
      isTextBox: true,
    });
    s.addText(b.d, {
      x: x + 0.1,
      y: 1.65,
      w: 1.55,
      h: 0.5,
      fontSize: 12,
      fontFace: "Calibri",
      color: C.text,
      margin: 0,
      isTextBox: true,
    });
  });

  s.addText("Корреляция с Age (train, lab5)", {
    x: 0.5,
    y: 2.55,
    w: 9,
    h: 0.28,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });

  // lab5 corr_with_age — top positives + density for contrast
  roundedTable(
    s,
    [
      hdr(["Признак", "corr(Age)", "смысл"]),
      row(["Height", "0.55", "размер → возраст"], TBL.cell),
      row(["Whole_weight", "0.53", "вес ≈ прокси"], TBL.cellAlt),
      row(["Diameter", "0.53", "оставили (<0.9)"], TBL.cell),
      row(["Length", "0.50", "базовый размер"], TBL.cellAlt),
      row(["density_proxy", "0.09", "слабая линейно"], TBL.warn),
    ],
    { x: 0.5, y: 2.85, w: 9.0, colW: [2.4, 1.6, 5.0], rowH: 0.32 }
  );
  addFooter(s, 6);
  s.addNotes(
    "Ratios и density_proxy. Corr с Age: Height и вес сильнее всего; density слабая линейно. Diameter не выкинули."
  );
}

// ========== SLIDE 7: Models + CV leaderboard ==========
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
    y: 0.22,
    w: 9,
    h: 0.26,
    fontSize: 14,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Три семейства + четыре масштаба", {
    x: 0.5,
    y: 0.48,
    w: 9,
    h: 0.4,
    fontSize: 24,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  [
    { name: "ElasticNet", why: "линейное + L1/L2" },
    { name: "Random Forest", why: "нелинейности" },
    { name: "CatBoost", why: "табличный бустинг" },
  ].forEach((m, i) => {
    const x = 0.5 + i * 3.1;
    card(s, x, 1.0, 2.95, 1.15, C.dark);
    s.addText(m.name, {
      x: x + 0.2,
      y: 1.15,
      w: 2.55,
      h: 0.35,
      fontSize: 16,
      fontFace: "Calibri",
      bold: true,
      color: C.accent,
      margin: 0,
      isTextBox: true,
    });
    s.addText(m.why, {
      x: x + 0.2,
      y: 1.55,
      w: 2.55,
      h: 0.4,
      fontSize: 13,
      fontFace: "Calibri",
      color: C.white,
      margin: 0,
      isTextBox: true,
    });
  });

  s.addText("Лучший CV RMSE по семейству (direct) · Dummy — планка", {
    x: 0.5,
    y: 2.35,
    w: 9,
    h: 0.28,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });

  // best per family from lab5 direct leaderboard + Dummy test RMSE
  roundedTable(
    s,
    [
      hdr(["Модель", "лучший scale", "CV RMSE"]),
      row(["CatBoost", "Standard", "2.48"], TBL.warn),
      row(["Random Forest", "Standard", "2.49"], TBL.cell),
      row(["ElasticNet", "Standard", "2.55"], TBL.cellAlt),
      row(["Dummy (test)", "—", "3.11"], TBL.cell),
    ],
    { x: 0.5, y: 2.65, w: 9.0, colW: [3.2, 2.8, 3.0], rowH: 0.36 }
  );

  s.addText("RMSE — primary Optuna · raw / Standard / MinMax / Robust · 5-fold CV", {
    x: 0.5,
    y: 4.85,
    w: 9,
    h: 0.3,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.muted,
    margin: 0,
    isTextBox: true,
  });
  addFooter(s, 7);
  s.addNotes(
    "Пул трёх семейств. Лидерборд: CatBoost 2.48, RF 2.49, Elastic 2.55; Dummy test 3.11 — нижняя планка."
  );
}

// ========== SLIDE 8: Direct vs two-stage + RMSE bars ==========
{
  const s = pres.addSlide();
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: C.cream },
  });
  roundedImage(s, IMG.weight, 5.35 + S.padLg, S.padLg, 4.65 - 2 * S.padLg, 5.625 - 2 * S.padLg);

  s.addText("Кульминация", {
    x: 0.35,
    y: 0.22,
    w: 5.0,
    h: 0.26,
    fontSize: 13,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });
  s.addText("Прямая vs двухэтапная", {
    x: 0.35,
    y: 0.5,
    w: 5.0,
    h: 0.4,
    fontSize: 22,
    fontFace: "Cambria",
    bold: true,
    color: C.text,
    margin: 0,
    isTextBox: true,
  });

  s.addText("Test RMSE (меньше = лучше)", {
    x: 0.35,
    y: 1.05,
    w: 5.0,
    h: 0.28,
    fontSize: 12,
    fontFace: "Calibri",
    color: C.accent2,
    bold: true,
    margin: 0,
    isTextBox: true,
  });

  // horizontal bars — scale max ~3.2 so Dummy fills most of track
  const barMax = 4.6;
  const rmseMax = 3.2;
  const bars = [
    { label: "Dummy", v: 3.11, fill: C.muted, y: 1.45 },
    { label: "Прямая", v: 2.62, fill: C.accent, y: 2.35 },
    { label: "2-этап e2e", v: 2.6, fill: C.accent2, y: 3.25 },
  ];
  bars.forEach((b) => {
    s.addText(b.label, {
      x: 0.35,
      y: b.y,
      w: 5.0,
      h: 0.25,
      fontSize: 13,
      fontFace: "Calibri",
      bold: true,
      color: C.text,
      margin: 0,
      isTextBox: true,
    });
    // track
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.35,
      y: b.y + 0.32,
      w: barMax,
      h: 0.38,
      fill: { color: C.card },
      rectRadius: S.r,
    });
    const bw = Math.max(0.35, (b.v / rmseMax) * barMax);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.35,
      y: b.y + 0.32,
      w: bw,
      h: 0.38,
      fill: { color: b.fill },
      rectRadius: S.r,
    });
    s.addText(String(b.v), {
      x: 0.45,
      y: b.y + 0.36,
      w: 1.2,
      h: 0.3,
      fontSize: 13,
      fontFace: "Calibri",
      bold: true,
      color: C.white,
      margin: 0,
      isTextBox: true,
    });
  });

  card(s, 0.35, 4.35, 5.0, 0.85, C.dark);
  s.addText("Победитель по CV: прямая CatBoost + Standard", {
    x: 0.5,
    y: 4.45,
    w: 4.7,
    h: 0.3,
    fontSize: 12,
    fontFace: "Calibri",
    bold: true,
    color: C.accent,
    margin: 0,
    isTextBox: true,
  });
  s.addText("CV 2.48 vs 2-этап 2.50 · на test e2e чуть лучше — выбор по CV", {
    x: 0.5,
    y: 4.8,
    w: 4.7,
    h: 0.28,
    fontSize: 11,
    fontFace: "Calibri",
    color: C.white,
    margin: 0,
    isTextBox: true,
  });
  addFooter(s, 8);
  s.addNotes(
    "Бары — Test RMSE. Победитель по CV: прямая CatBoost+Standard (2.48). На test e2e 2.60 чуть лучше прямой 2.62 — выбор по CV."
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

  // chart in rounded frame (rLg / padLg even scale)
  card(s, 0.4, 1.25, 6.15, 3.75, C.white, S.rLg);
  roundedImage(
    s,
    IMG.shap,
    0.4 + S.padLg,
    1.25 + S.padLg,
    6.15 - 2 * S.padLg,
    3.75 - 2 * S.padLg
  );

  card(s, 6.8, 1.25, 2.8, 3.75, C.card, S.rLg);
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

const out = path.join(__dirname, "dz_avatar_fit242_draft_tables.pptx");
pres.writeFile({ fileName: out }).then(() => {
  console.log("Wrote", out);
});
