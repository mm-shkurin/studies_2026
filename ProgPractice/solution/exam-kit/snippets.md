# Синтаксис: Pipeline, GridSearchCV, joblib

Короткие вызовы для модуля В и загрузки модели в модуле С. Это напоминание синтаксиса, не готовое решение и не файл сдачи.

Подробные карточки функций — в `B/README.md` (пункты 2.4 и 2.6). Обоснование выбора моделей, сеток и метрик пишет студент.

Имена столбцов ниже — ориентир. На экзамене подставить свой итоговый набор модуля А.

Лекция 2: `OneHotEncoder(..., handle_unknown='ignore')`. Лекция 4: масштаб `StandardScaler` для линейных моделей и kNN. Лекция 5: подбор гиперпараметров на train с кросс-валидацией; test для выбора сетки не использовать.

---

## 1. Pipeline и ColumnTransformer

Собрать кодирование категорий, масштаб чисел и классификатор в один объект. Тогда в пункте 2.6 сохраняется вся цепочка, а модуль С не повторяет препроцессинг вручную.

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression

NUM_COLS = ["lw_x", "age", "height_in", "weight_lbs"]  # свой список
CAT_COLS = ["gender", "race"]  # свой список; пустой — если категории уже закодированы

num_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
])

prep = ColumnTransformer([
    ("num", num_pipe, NUM_COLS),
    ("cat", cat_pipe, CAT_COLS),
])

model = Pipeline([
    ("prep", prep),
    ("clf", LogisticRegression(max_iter=1000, random_state=42)),
])

model.fit(X_train, y_train)
pred = model.predict(X_test)
proba = model.predict_proba(X_test)
```

Смотреть:

- `fit` только на train;
- в `X_train` есть все имена из `NUM_COLS` и `CAT_COLS`;
- `predict` на test идёт по тем же столбцам, без ручного повторного `fit` кодировщика.

Типичные ошибки:

- обучить `StandardScaler` или `OneHotEncoder` на всей таблице до разбиения;
- для `Pipeline` передать в `GridSearchCV` параметр `C`, а не `clf__C`;
- сохранить один классификатор, а в модуле С подать сырые `gender` / `race`.

Для леса и CatBoost масштаб часто не обязателен: шаг `scaler` можно убрать, кодирование категорий оставить, если модель не принимает строки.

---

## 2. GridSearchCV

Перебрать сетку на train с кросс-валидацией. После `fit` лучшая уже переобученная модель лежит в `best_estimator_`, если `refit=True`.

```python
from sklearn.model_selection import GridSearchCV, StratifiedKFold

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

param_grid = {
    "clf__C": [0.1, 1.0, 10.0],
}

search = GridSearchCV(
    estimator=model,
    param_grid=param_grid,
    scoring="f1_weighted",
    cv=cv,
    n_jobs=-1,
    refit=True,
)
search.fit(X_train, y_train)

print(search.best_params_)
print(search.best_score_)  # средняя метрика CV, ещё не test
best_model = search.best_estimator_
```

Смотреть:

- `best_score_` — валидация, не итог пункта 2.5;
- имена ключей сетки совпадают с шагами `Pipeline` (`clf__...`, `prep__num__scaler__...`);
- для леса пример сетки: `{"clf__n_estimators": [100, 300], "clf__max_depth": [None, 10]}`.

Типичные ошибки:

- вызвать `search.fit(X_test, y_test)`;
- взять метрику `best_score_` как качество на отложенной выборке;
- сохранить объект `search` вместо `search.best_estimator_`.

Метод курса в ноутбуке лекции 5 — Optuna + `cross_val_score`. `GridSearchCV` допустим: задание требует кросс-валидацию, не имя библиотеки.

Метрику подбора выбрать заранее. Для неравных классов разумны `f1_weighted` или `f1_macro`. Имя метрики в отчёте писать явно. Формулировку задания «weighted accuracy» в пункте 2.5 не подменять молча.

---

## 3. joblib.dump и joblib.load

Сохранить лучшую уже обученную модель и сразу проверить загрузку.

```python
import joblib

joblib.dump(best_model, "best_model.joblib")

loaded = joblib.load("best_model.joblib")
check = loaded.predict(X_test.head())
print(check)
print((check == best_model.predict(X_test.head())).all())
```

Смотреть:

- файл появился, размер не нулевой;
- контрольный `predict` совпал с моделью в памяти;
- в файле тот же объект, который пойдёт в модуль С.

Типичные ошибки:

- сохранить необученный объект;
- сохранить `GridSearchCV` вместо `best_estimator_`;
- в приложении вызвать `predict` не на тех столбцах, на которых учили `Pipeline`.

Файл модели кладут в `data.zip` модуля В вместе с обработанными CSV.
