"""Каркас дашборда модуля С.

Запуск из папки модуля:
    streamlit run app_template.py

Студент на экзамене подставляет свою модель, список полей и тексты страниц.
Этот файл — каркас комплекта, не готовая сдача.
"""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
SAMPLE_PATH = APP_DIR / "sample_input.csv"

# Кандидаты файла модели: свой файл рядом с приложением, затем учебный пример модуля В.
MODEL_CANDIDATES = [
    APP_DIR / "best_model.joblib",
    APP_DIR.parent / "B" / "example_out" / "best_model.joblib",
]

# Запасной список полей, если у объекта модели нет feature_names_in_.
# На экзамене заменить списком своей модели модуля В.
FEATURE_COLS_FALLBACK = [
    "lw_x",
    "lw_y",
    "lw_z",
    "lh_x",
    "lh_y",
    "lh_z",
    "la_x",
    "la_y",
    "la_z",
    "ra_x",
    "ra_y",
    "ra_z",
    "age",
    "height_in",
    "weight_lbs",
    "right_handed",
    "gender",
    "race",
]

# Константа заглушки из введения модуля С. Студент выбирает метку сам.
FALLBACK_LABEL = "non-study activity"


class ConstantModel:
    """Заглушка: одно и то же предсказание на каждую строку."""

    def __init__(self, label: str) -> None:
        self.label = label
        self.classes_ = [label]

    def predict(self, X):  # noqa: ANN001 — каркас, без жёсткой типизации sklearn
        n = len(X)
        return [self.label] * n


def find_model_path() -> Path | None:
    for path in MODEL_CANDIDATES:
        if path.exists():
            return path
    return None


@st.cache_resource
def load_model():
    path = find_model_path()
    if path is None:
        return ConstantModel(FALLBACK_LABEL), None, True
    model = joblib.load(path)
    return model, path, False


def feature_columns(model) -> list[str]:
    names = getattr(model, "feature_names_in_", None)
    if names is not None:
        return [str(name) for name in names]
    return list(FEATURE_COLS_FALLBACK)


def model_classes(model) -> list[str]:
    classes = getattr(model, "classes_", None)
    if classes is not None:
        return [str(value) for value in classes]
    named_steps = getattr(model, "named_steps", None)
    if named_steps:
        last = list(named_steps.values())[-1]
        classes = getattr(last, "classes_", None)
        if classes is not None:
            return [str(value) for value in classes]
    return []


def detect_sep(raw: bytes) -> str:
    first_line = raw.splitlines()[0].decode("utf-8", errors="replace")
    if first_line.count("$") > first_line.count(","):
        return "$"
    return ","


def read_uploaded_csv(uploaded) -> pd.DataFrame:
    raw = uploaded.getvalue()
    sep = detect_sep(raw)
    uploaded.seek(0)
    frame = pd.read_csv(uploaded, sep=sep)
    frame.attrs["sep"] = sep
    return frame


def build_conclusion(frame: pd.DataFrame, predicted) -> pd.DataFrame:
    conclusion = pd.DataFrame(
        {
            "subj_id": frame["subj_id"].astype(str).to_numpy(),
            "predict": predicted,
        }
    )
    return conclusion


def page_welcome(model, model_path: Path | None, used_fallback: bool) -> None:
    st.title("Рекомендательная система профиля активности")
    st.header("Исходный набор данных")
    st.markdown(
        """
На экзамене этот блок заполняет студент по своим результатам модулей А и В.

Учебная справка по файлам комплекта (не текст сдачи):

- признаки — `data.csv`, разделитель `$`; метки — `labels.csv`, столбец `activity`;
- в сырой выборке 4000 записей и 32 `subj_id`;
- модуль А удаляет класс `ascending stairs`, для классификации остаются четыре метки:
  `walking`, `descending stairs`, `driving`, `non-study activity`;
- в `Описание.pdf` есть расхождения с файлами: там указано 200 человек, в выборке 32;
  `descending` ошибочно переведён как «подъём».
"""
    )
    st.header("Механизм выбранной модели")
    if used_fallback:
        st.warning(
            "Файл модели не найден. Работает константная заглушка модуля С: "
            f"на каждую строку возвращается `{FALLBACK_LABEL}`."
        )
    else:
        st.success(f"Модель загружена из `{model_path.name}`.")
    cols = feature_columns(model)
    classes = model_classes(model)
    st.markdown(
        f"""
1. Пользователь загружает CSV с данными о человеке.
2. Приложение оставляет поля, которые ждёт модель: `{', '.join(cols)}`.
3. Объект модели считает `predict` для каждой строки.
4. Заключение собирается как таблица из двух колонок: `subj_id` и `predict`.

Классы модели: `{', '.join(classes) if classes else 'не удалось прочитать classes_'}`.

Текст «как устроена именно ваша модель» (логистическая регрессия, лес, бустинг,
`Pipeline` с кодированием категорий) студент пишет по отчёту модуля В.
"""
    )


def page_predict(model, used_fallback: bool) -> None:
    st.title("Получение предсказания")
    st.markdown(
        "Загрузите CSV с данными о человеке. "
        "Учебный пример лежит рядом: `sample_input.csv`."
    )
    if used_fallback:
        st.warning("Сейчас используется константная заглушка, а не модель модуля В.")

    uploaded = st.file_uploader("Файл с данными о человеке", type=["csv"])
    if uploaded is None:
        st.info("Файл ещё не выбран.")
        return

    try:
        frame = read_uploaded_csv(uploaded)
    except Exception as exc:  # noqa: BLE001 — показать ошибку чтения на экране
        st.error(f"Не удалось прочитать CSV: {exc}")
        return

    st.write(f"Прочитано строк: {len(frame)}, столбцов: {frame.shape[1]}, разделитель: `{frame.attrs.get('sep')}`")
    st.dataframe(frame.head(20), width="stretch")

    if "subj_id" not in frame.columns:
        st.error("В файле нет столбца `subj_id`. Заключение собрать нельзя.")
        return

    needed = feature_columns(model)
    missing = [name for name in needed if name not in frame.columns]
    if missing and not isinstance(model, ConstantModel):
        st.error("Не хватает столбцов, которые ждёт модель: " + ", ".join(missing))
        return

    work = frame.copy()
    if needed and all(name in work.columns for name in needed):
        features = work[needed]
    else:
        features = work

    try:
        predicted = model.predict(features)
    except Exception as exc:  # noqa: BLE001
        st.error(
            "Модель не смогла посчитать predict. "
            "Проверьте пропуски, категории и совпадение столбцов с модулем В. "
            f"Текст ошибки: {exc}"
        )
        return

    conclusion = build_conclusion(frame, predicted)
    st.subheader("Заключение")
    st.dataframe(conclusion, width="stretch")

    csv_bytes = conclusion.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Скачать заключение CSV",
        data=csv_bytes,
        file_name="conclusion.csv",
        mime="text/csv",
    )


def main() -> None:
    st.set_page_config(
        page_title="Профиль активности",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    model, model_path, used_fallback = load_model()

    with st.sidebar:
        screen = st.radio(
            "Экран",
            ("Данные и модель", "Предсказание"),
        )
        st.caption("Каркас комплекта. Тексты и модель студент заменяет на экзамене.")
        if SAMPLE_PATH.exists():
            st.caption(f"Учебный файл: {SAMPLE_PATH.name}")

    if screen == "Данные и модель":
        page_welcome(model, model_path, used_fallback)
    else:
        page_predict(model, used_fallback)


if __name__ == "__main__":
    main()
