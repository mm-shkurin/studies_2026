# -*- coding: utf-8 -*-
"""Build lab5.ipynb from lab4 base: keep §§1–2 raw, expand §§3–5."""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "lab5" / "lab5.ipynb"
OUT = SRC

nb = json.loads(SRC.read_text(encoding="utf-8"))

# Clear execution outputs for a clean rebuild (markdown must NOT have outputs/execution_count)
for c in nb["cells"]:
    c.pop("metadata", None)
    c["metadata"] = {}
    if c["cell_type"] == "code":
        c["outputs"] = []
        c["execution_count"] = None
    else:
        c.pop("outputs", None)
        c.pop("execution_count", None)


def md(src: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in src.strip("\n").split("\n")]}


def code(src: str) -> dict:
    lines = src.strip("\n").split("\n")
    return {
        "cell_type": "code",
        "metadata": {},
        "execution_count": None,
        "outputs": [],
        "source": [ln + "\n" for ln in lines],
    }


# Fix imports cell: add ML stack used later (lazy ok, but seed stays)
imports = "".join(nb["cells"][0]["source"])
if "optuna" not in imports:
    nb["cells"][0] = code(
        """
import os
import pandas as pd
import numpy as np
import typing as t
import warnings
import missingno as msgn
import matplotlib.pyplot as plt
import seaborn as sns
from IPython.display import display
warnings.filterwarnings('ignore')

seed = 42
np.random.seed(seed)
"""
    )

# Prepend short lab-5 framing after imports
intro = md(
    """
# ЛР 5. Обучение и интерпретация моделей (вариант 5 — Аватар)

Самодостаточный ноутбук: разделы 1–2 как в ЛР 4 (предобработка + генерация), далее полный §3–5 по вики ЛР 5.

**Решения карты:** 4 варианта данных (raw + Standard/MinMax/Robust); пул ≥3 регрессоров; Optuna+CV (RMSE); двухэтапная вес→возраст с independent-best и same-scale; без production и без §6; SHAP bee swarm.
"""
)
# Insert intro as cell 1 if not already
first_md = "".join(nb["cells"][1].get("source", [])) if len(nb["cells"]) > 1 else ""
if "ЛР 5" not in first_md:
    nb["cells"].insert(1, intro)

# Find §2.3 / §2.4 / §3 cells by heading text
def find_heading(prefix: str) -> int:
    for i, c in enumerate(nb["cells"]):
        if c["cell_type"] != "markdown":
            continue
        s = "".join(c["source"]).lstrip()
        if s.startswith(prefix):
            return i
    raise KeyError(prefix)

# After insert, indices shifted by +1 from original lab4
idx_23 = find_heading("## 2.3.")
idx_24 = find_heading("## 2.4.")
idx_3 = find_heading("# 3.")

# Replace from §2.3 through end with new content
new_tail = []

new_tail.append(
    md(
        """
## 2.3. Скалирование данных (анализ диспропорции)

По лекции 4 и ЛР 4: на continuous-признаках видна диспропорция масштабов (размеры / вес / ratios / density). One-hot `Type_*` не скалируем.

**Отличие от сдачи ЛР 4:** здесь **не** фиксируем один StandardScaler как вход обучения. Continuous оставляем в **сыром** виде; в §4 построим четыре варианта обработки (raw / Standard / MinMax / Robust) — требование вики ЛР 5 и образца лекции 5. Fit любого скалера — только на train.
"""
    )
)

new_tail.append(
    code(
        """
print('Масштабы continuous (raw, train) — проверка диспропорции:')
display(train_df[continuous_feature_cols].describe().T[['mean', 'std', 'min', 'max']])
print('OHE без скалирования:', ohe_cols)
print('Continuous оставляем raw до §4; 4 варианта масштаба строим там.')
"""
    )
)

new_tail.append(
    md(
        """
## 2.4. Подведение итогов раздела 2

- Добавлены 4 признака формы/плотности (как в ЛР 4).
- Пары с |corr| ≥ 0.9 обработаны в 2.2.
- Диспропорция масштабов зафиксирована; **единый скалер не применён** — перебор вариантов в §4 (ЛР 5).
- Target `Age` в трансформы не входил.
"""
    )
)

new_tail.append(
    md(
        """
# 3. Выбор моделей ML и метрик

По вики ЛР 5: визуализировать зависимости вход→цель, выбрать пул ≥3 моделей с обоснованием, задать метрики **до** обучения, зафиксировать search space, сохранить baseline Dummy.
"""
    )
)

new_tail.append(
    md(
        """
## 3.1. Визуализация зависимостей вход → Age

Чек-лист лекции 5 (слайды 7–9): heatmap корреляции Пирсона с таргетом и диаграммы рассеяния. Линейные связи → кандидаты ElasticNet; нелинейные / взаимодействия → деревья и бустинг.
"""
    )
)

new_tail.append(
    code(
        """
# Матрица признаков для прямой регрессии Age (все входы после §2, raw)
feature_cols_direct = [c for c in train_df.columns if c != 'Age']
cont_for_corr = [c for c in continuous_feature_cols if c in train_df.columns]

corr_with_age = train_df[cont_for_corr + ['Age']].corr()['Age'].drop('Age').sort_values(key=np.abs, ascending=False)
print('Корреляция continuous ↔ Age (train):')
display(corr_with_age.to_frame('corr_Age'))

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(
    train_df[cont_for_corr + ['Age']].corr(),
    annot=True, fmt='.2f', cmap='coolwarm', center=0, ax=ax
)
ax.set_title('Корреляции continuous + Age (train)')
plt.tight_layout()
plt.show()

# Диаграммы рассеяния: топ-4 по |corr| с Age
top_feats = corr_with_age.abs().sort_values(ascending=False).head(4).index.tolist()
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
for ax, col in zip(axes.ravel(), top_feats):
    ax.scatter(train_df[col], train_df['Age'], alpha=0.25, s=8)
    ax.set_xlabel(col)
    ax.set_ylabel('Age')
plt.suptitle('Рассеяние: сильнейшие continuous vs Age')
plt.tight_layout()
plt.show()
"""
    )
)

new_tail.append(
    md(
        """
## 3.2. Пул моделей (≥3) и принцип работы

Выборка после очистки ~3k объектов, признаков десятки — «малый» датасет по чек-листу лекции 5 (слайд 10): линейные модели, деревья, ансамбли/бустинг уместны; глубокие сети не берём.

| Модель | Почему в пуле | Принцип работы (кратко) |
|---|---|---|
| **ElasticNet** | Есть умеренные линейные corr с Age; интерпретируемые коэффициенты; L1+L2 при мультиколлинеарных размерах | Линейная регрессия со смешанной регуляризацией: `α` — сила штрафа, `l1_ratio` — доля Lasso vs Ridge |
| **RandomForestRegressor** | Нелинейности и взаимодействия размеров/веса без жёсткой параметризации | Ансамбль деревьев на бутстрэп-выборках; прогноз — среднее листьев; устойчивость к масштабу |
| **CatBoostRegressor** | Сильный табличный бустинг из образца лекции 5; хорошо на смешанных признаках | Градиентный бустинг на симметричных деревьях, упорядоченное кодирование/регуляризация; минимизация RMSE |

Классификаторы из образца Л5 не используем: таргет `Age` — регрессия.
"""
    )
)

new_tail.append(
    md(
        """
## 3.3. Метрики качества (до обучения)

- **RMSE** — primary для Optuna и отбора лучшего подхода (как `neg_root_mean_squared_error` в ноутбуке лекции 5): сильнее штрафует крупные ошибки возраста.
- **MAE** — интерпретируемая средняя ошибка в годах (как baseline ЛР 4); отчётная.
- **R²** — доля объяснённой дисперсии; вспомогательная.

Метрики выбираем до подбора гиперпараметров (слайд 14 лекции 5).
"""
    )
)

new_tail.append(
    md(
        """
## 3.4. Search space гиперпараметров

Пространства как в образце лекции 5 (регрессия). Число trials: **15** (ориентир образца 30; снижено с обоснованием — 4 scale × 3 модели × прямая + 2 ступени двухэтапной до демоэкзамена 20.12). CV = 5.
"""
    )
)

new_tail.append(
    code(
        """
from sklearn.linear_model import ElasticNet
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score, KFold
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
from sklearn.dummy import DummyRegressor
import optuna
from optuna.samplers import TPESampler
from catboost import CatBoostRegressor
import shap

optuna.logging.set_verbosity(optuna.logging.WARNING)

N_TRIALS = 15          # ориентир лекции 30; снижено из‑за объёма экспериментов
CV_FOLDS = 5
OPTUNA_TIMEOUT = 1800  # сек на один study
PRIMARY_SCORING = 'neg_root_mean_squared_error'

print(f'N_TRIALS={N_TRIALS}, CV={CV_FOLDS}, seed={seed}')
"""
    )
)

new_tail.append(
    md(
        """
## 3.5. Baseline: DummyRegressor

Повторяем ЛР 4: `strategy='mean'` по `Age`, MAE и RMSE на train/test — нижняя планка для §5.
"""
    )
)

new_tail.append(
    code(
        """
y_train = train_df['Age'].to_numpy()
y_test = test_df['Age'].to_numpy()

baseline = DummyRegressor(strategy='mean')
baseline.fit(train_df[feature_cols_direct], y_train)
pred_tr = baseline.predict(train_df[feature_cols_direct])
pred_te = baseline.predict(test_df[feature_cols_direct])

def rmse(y_true, y_pred):
    return float(mean_squared_error(y_true, y_pred) ** 0.5)

baseline_metrics = {
    'train_MAE': mean_absolute_error(y_train, pred_tr),
    'train_RMSE': rmse(y_train, pred_tr),
    'test_MAE': mean_absolute_error(y_test, pred_te),
    'test_RMSE': rmse(y_test, pred_te),
    'constant': float(np.asarray(baseline.constant_).ravel()[0]),
}
print('Dummy mean Age:', baseline_metrics['constant'])
print(f\"Train MAE={baseline_metrics['train_MAE']:.4f}, RMSE={baseline_metrics['train_RMSE']:.4f}\")
print(f\"Test  MAE={baseline_metrics['test_MAE']:.4f}, RMSE={baseline_metrics['test_RMSE']:.4f}\")
"""
    )
)

new_tail.append(
    md(
        """
# 4. Обучение ML-моделей и подбор гиперпараметров

Для **каждого** варианта данных (raw / Standard / MinMax / Robust) и **каждой** модели пула — Optuna + 5-fold CV по RMSE. Затем двухэтапная схема на тех же 4 scale (independent-best ступени, same-scale). Лучший подход — по Age end-to-end CV-RMSE; финальная модель — fit на всём train.
"""
    )
)

new_tail.append(
    md(
        """
## 4.1. Подготовка четырёх вариантов матриц

Скалеры fit только на continuous train; OHE без изменений. Для двухэтапной: stage1 без `Whole_weight` и `density_proxy`; stage2 — признаки + вес (+ density от **текущего** веса).
"""
    )
)

new_tail.append(
    code(
        """
WEIGHT_COL = 'Whole_weight'
DENSITY_COL = 'density_proxy'
eps = 1e-9

assert WEIGHT_COL in continuous_feature_cols
stage1_cont = [c for c in continuous_feature_cols if c not in (WEIGHT_COL, DENSITY_COL)]
print('stage1 continuous:', stage1_cont)
print('direct continuous:', continuous_feature_cols)


def rebuild_density(df: pd.DataFrame, weight_col: str = WEIGHT_COL) -> pd.Series:
    volume = df['Length'] * df['Diameter'] * df['Height']
    return df[weight_col] / (volume + eps)


def make_xy_direct(df: pd.DataFrame, cont_scaled: np.ndarray):
    X = pd.DataFrame(cont_scaled, columns=continuous_feature_cols, index=df.index)
    for c in ohe_cols:
        X[c] = df[c].to_numpy()
    return X, df['Age'].to_numpy()


def make_xy_stage1(df: pd.DataFrame, cont_scaled_full: np.ndarray):
    full = pd.DataFrame(cont_scaled_full, columns=continuous_feature_cols, index=df.index)
    X = full[stage1_cont].copy()
    for c in ohe_cols:
        X[c] = df[c].to_numpy()
    return X, df[WEIGHT_COL].to_numpy()


def make_xy_stage2(df: pd.DataFrame, cont_scaled_full: np.ndarray):
    full = pd.DataFrame(cont_scaled_full, columns=continuous_feature_cols, index=df.index)
    X = full.copy()
    for c in ohe_cols:
        X[c] = df[c].to_numpy()
    return X, df['Age'].to_numpy()


def fit_scale_variants(train_df, test_df):
    raw_train = train_df[continuous_feature_cols].to_numpy(dtype=float)
    raw_test = test_df[continuous_feature_cols].to_numpy(dtype=float)
    variants = {'raw': (raw_train, raw_test, None)}
    for name, Cls in [('std', StandardScaler), ('mm', MinMaxScaler), ('rs', RobustScaler)]:
        sc = Cls()
        tr = sc.fit_transform(raw_train)
        te = sc.transform(raw_test)
        variants[name] = (tr, te, sc)
    return variants


scale_variants = fit_scale_variants(train_df, test_df)
print('Варианты данных:', list(scale_variants.keys()))


def transform_with_weight(df, scaler, weight_values):
    # replace-then-transform: вес и density в raw, затем тот же scaler
    tmp = df.copy()
    tmp[WEIGHT_COL] = weight_values
    if DENSITY_COL in continuous_feature_cols:
        tmp[DENSITY_COL] = rebuild_density(tmp)
    arr = tmp[continuous_feature_cols].to_numpy(dtype=float)
    if scaler is None:
        return arr
    return scaler.transform(arr)
"""
    )
)

new_tail.append(
    md(
        """
## 4.2. Функции Optuna для регрессоров пула
"""
    )
)

new_tail.append(
    code(
        """
def cv_rmse(model, X, y) -> float:
    scores = cross_val_score(
        model, X, y, cv=KFold(n_splits=CV_FOLDS, shuffle=True, random_state=seed),
        scoring=PRIMARY_SCORING, n_jobs=1,
    )
    return float(np.mean(scores))  # neg RMSE


def find_best_elastic(X, y, n_trials=N_TRIALS):
    def objective(trial):
        model = ElasticNet(
            alpha=trial.suggest_float('alpha', 1e-4, 10.0, log=True),
            l1_ratio=trial.suggest_float('l1_ratio', 0.05, 0.95),
            max_iter=10000,
            random_state=seed,
        )
        return cv_rmse(model, X, y)

    study = optuna.create_study(direction='maximize', sampler=TPESampler(seed=seed, n_startup_trials=5))
    study.optimize(objective, n_trials=n_trials, timeout=OPTUNA_TIMEOUT, show_progress_bar=False, gc_after_trial=True)
    return study.best_params, study.best_value


def find_best_rf(X, y, n_trials=N_TRIALS):
    def objective(trial):
        model = RandomForestRegressor(
            n_estimators=trial.suggest_int('n_estimators', 100, 500, step=100),
            max_depth=trial.suggest_int('max_depth', 4, 20),
            min_samples_split=trial.suggest_int('min_samples_split', 2, 20),
            min_samples_leaf=trial.suggest_int('min_samples_leaf', 1, 10),
            random_state=seed,
            n_jobs=1,
        )
        return cv_rmse(model, X, y)

    study = optuna.create_study(direction='maximize', sampler=TPESampler(seed=seed, n_startup_trials=5))
    study.optimize(objective, n_trials=n_trials, timeout=OPTUNA_TIMEOUT, show_progress_bar=False, gc_after_trial=True)
    return study.best_params, study.best_value


def find_best_catboost(X, y, n_trials=N_TRIALS):
    def objective(trial):
        model = CatBoostRegressor(
            iterations=trial.suggest_int('iterations', 200, 800, step=200),
            depth=trial.suggest_int('depth', 4, 8),
            learning_rate=trial.suggest_float('learning_rate', 0.01, 0.2, log=True),
            l2_leaf_reg=trial.suggest_float('l2_leaf_reg', 1.0, 10.0, log=True),
            loss_function='RMSE',
            verbose=0,
            random_seed=seed,
            thread_count=1,
        )
        return cv_rmse(model, X, y)

    study = optuna.create_study(direction='maximize', sampler=TPESampler(seed=seed, n_startup_trials=5))
    study.optimize(objective, n_trials=n_trials, timeout=OPTUNA_TIMEOUT, show_progress_bar=False, gc_after_trial=True)
    return study.best_params, study.best_value


SEARCHERS = {
    'elastic': (find_best_elastic, lambda p: ElasticNet(**p, max_iter=10000, random_state=seed)),
    'rf': (find_best_rf, lambda p: RandomForestRegressor(**p, random_state=seed, n_jobs=1)),
    'catboost': (find_best_catboost, lambda p: CatBoostRegressor(**p, loss_function='RMSE', verbose=0, random_seed=seed, thread_count=1)),
}
"""
    )
)

new_tail.append(
    md(
        """
## 4.3. Прямая регрессия Age: Optuna × модели × scale
"""
    )
)

new_tail.append(
    code(
        """
direct_results = []  # rows: scale, model, cv_neg_rmse, params

for scale_name, (tr_cont, te_cont, scaler) in scale_variants.items():
    X_tr, y_tr = make_xy_direct(train_df, tr_cont)
    print(f'\\n=== DIRECT scale={scale_name} X={X_tr.shape} ===')
    for model_name, (search_fn, _) in SEARCHERS.items():
        params, best_neg = search_fn(X_tr, y_tr)
        print(f'  {model_name}: cv_RMSE={-best_neg:.4f}, params={params}')
        direct_results.append({
            'approach': 'direct',
            'scale': scale_name,
            'model': model_name,
            'cv_neg_rmse': best_neg,
            'cv_rmse': -best_neg,
            'params': params,
        })

direct_df = pd.DataFrame(direct_results).sort_values('cv_rmse')
display(direct_df.drop(columns=['params']))
best_direct = direct_df.iloc[0].to_dict()
print('Лучшая прямая:', {k: best_direct[k] for k in ['scale', 'model', 'cv_rmse']})
"""
    )
)

new_tail.append(
    md(
        """
## 4.4. Двухэтапная схема: Optuna по ступеням × scale

На каждом scale: лучшая модель ступени 1 (вес) и ступени 2 (Age | признаки+вес) по своим CV-RMSE → склейка same-scale → оценка Age e2e (ŵ на валидации через CV-протокол: для простоты e2e RMSE считаем на полном train через KFold вручную с ŵ out-of-fold).
"""
    )
)

new_tail.append(
    code(
        """
def oof_stage1_predictions(model_factory, X, y_weight):
    \"\"\"Out-of-fold ŵ на train для честной e2e-оценки.\"\"\"
    oof = np.zeros(len(y_weight), dtype=float)
    kf = KFold(n_splits=CV_FOLDS, shuffle=True, random_state=seed)
    for tr_idx, va_idx in kf.split(X):
        m = model_factory()
        m.fit(X.iloc[tr_idx], y_weight[tr_idx])
        oof[va_idx] = m.predict(X.iloc[va_idx])
    return oof


two_stage_stage_results = []  # per scale, per stage, per model
two_stage_e2e = []

for scale_name, (tr_cont, te_cont, scaler) in scale_variants.items():
    print(f'\\n=== TWO-STAGE scale={scale_name} ===')
    X1_tr, yw_tr = make_xy_stage1(train_df, tr_cont)
    # stage2 HPO on TRUE weight: rebuild cont with true weight (already true in tr_cont)
    X2_tr_true, y_age_tr = make_xy_stage2(train_df, tr_cont)

    stage_best = {}
    for stage_name, X_tr, y_tr in [('stage1', X1_tr, yw_tr), ('stage2', X2_tr_true, y_age_tr)]:
        best_m, best_neg, best_params = None, -np.inf, None
        for model_name, (search_fn, factory) in SEARCHERS.items():
            params, neg = search_fn(X_tr, y_tr)
            print(f'  {stage_name}/{model_name}: cv_RMSE={-neg:.4f}')
            two_stage_stage_results.append({
                'scale': scale_name, 'stage': stage_name, 'model': model_name,
                'cv_rmse': -neg, 'cv_neg_rmse': neg, 'params': params,
            })
            if neg > best_neg:
                best_m, best_neg, best_params = model_name, neg, params
        stage_best[stage_name] = {'model': best_m, 'params': best_params, 'cv_rmse': -best_neg}
        print(f'  >> best {stage_name}: {best_m}, RMSE={-best_neg:.4f}')

    # e2e with OOF ŵ
    factory1 = SEARCHERS[stage_best['stage1']['model']][1]
    factory2 = SEARCHERS[stage_best['stage2']['model']][1]
    m1_params = stage_best['stage1']['params']
    m2_params = stage_best['stage2']['params']

    oof_w = oof_stage1_predictions(lambda: factory1(m1_params), X1_tr, yw_tr)
    # rebuild scaled matrix with OOF weights (replace-then-transform)
    tr_cont_oof = transform_with_weight(train_df, scaler, oof_w)
    X2_oof, _ = make_xy_stage2(train_df, tr_cont_oof)

    # CV RMSE of stage2 model on OOF-features predicting Age
    e2e_neg = cv_rmse(factory2(m2_params), X2_oof, y_age_tr)
    two_stage_e2e.append({
        'approach': 'two_stage',
        'scale': scale_name,
        'stage1_model': stage_best['stage1']['model'],
        'stage2_model': stage_best['stage2']['model'],
        'stage1_params': m1_params,
        'stage2_params': m2_params,
        'cv_rmse_e2e': -e2e_neg,
        'cv_neg_rmse': e2e_neg,
    })
    print(f'  e2e Age CV_RMSE={-e2e_neg:.4f}')

stage_res_df = pd.DataFrame(two_stage_stage_results)
e2e_df = pd.DataFrame(two_stage_e2e).sort_values('cv_rmse_e2e')
display(e2e_df.drop(columns=[c for c in e2e_df.columns if 'params' in c]))
best_two = e2e_df.iloc[0].to_dict()
print('Лучшая двухэтапная:', {k: best_two[k] for k in ['scale', 'stage1_model', 'stage2_model', 'cv_rmse_e2e']})
"""
    )
)

new_tail.append(
    md(
        """
## 4.5. Выбор лучшего подхода и обучение на всём train
"""
    )
)

new_tail.append(
    code(
        """
candidates = []
candidates.append({
    'approach': 'direct',
    'scale': best_direct['scale'],
    'cv_rmse': best_direct['cv_rmse'],
    'meta': best_direct,
})
candidates.append({
    'approach': 'two_stage',
    'scale': best_two['scale'],
    'cv_rmse': best_two['cv_rmse_e2e'],
    'meta': best_two,
})
cand_df = pd.DataFrame([{k: c[k] for k in ['approach', 'scale', 'cv_rmse']} for c in candidates]).sort_values('cv_rmse')
display(cand_df)
winner = min(candidates, key=lambda c: c['cv_rmse'])
print('Победитель по CV Age:', winner['approach'], winner['scale'], 'RMSE', winner['cv_rmse'])

# Fit winner on full train
scale_name = winner['scale']
tr_cont, te_cont, scaler = scale_variants[scale_name]

if winner['approach'] == 'direct':
    meta = winner['meta']
    factory = SEARCHERS[meta['model']][1]
    final_model = factory(meta['params'])
    X_tr, y_tr = make_xy_direct(train_df, tr_cont)
    X_te, y_te = make_xy_direct(test_df, te_cont)
    final_model.fit(X_tr, y_tr)
    final_bundle = {
        'approach': 'direct',
        'scale': scale_name,
        'model_name': meta['model'],
        'model': final_model,
        'scaler': scaler,
        'X_train': X_tr,
        'X_test': X_te,
    }
else:
    meta = winner['meta']
    f1 = SEARCHERS[meta['stage1_model']][1]
    f2 = SEARCHERS[meta['stage2_model']][1]
    m1 = f1(meta['stage1_params'])
    m2 = f2(meta['stage2_params'])
    X1_tr, yw_tr = make_xy_stage1(train_df, tr_cont)
    X1_te, yw_te = make_xy_stage1(test_df, te_cont)
    m1.fit(X1_tr, yw_tr)
    # stage2 on true weight for final fit (as HPO)
    X2_tr, y_tr = make_xy_stage2(train_df, tr_cont)
    m2.fit(X2_tr, y_tr)
    # test e2e with predicted weight
    w_hat_te = m1.predict(X1_te)
    te_cont_hat = transform_with_weight(test_df, scaler, w_hat_te)
    X2_te, y_te = make_xy_stage2(test_df, te_cont_hat)
    # also train preds for overfitting check
    w_hat_tr = m1.predict(X1_tr)
    tr_cont_hat = transform_with_weight(train_df, scaler, w_hat_tr)
    X2_tr_hat, _ = make_xy_stage2(train_df, tr_cont_hat)
    final_bundle = {
        'approach': 'two_stage',
        'scale': scale_name,
        'model_name': f\"{meta['stage1_model']}->{meta['stage2_model']}\",
        'model_s1': m1,
        'model_s2': m2,
        'scaler': scaler,
        'X_train_e2e': X2_tr_hat,
        'X_test_e2e': X2_te,
        'X1_test': X1_te,
        'yw_test': yw_te,
        'stage_metrics_ready': True,
    }

print('Финальный подход:', final_bundle['approach'], final_bundle.get('model_name'))
"""
    )
)

new_tail.append(
    md(
        """
# 5. Метрики на новых данных и интерпретация
"""
    )
)

new_tail.append(
    md(
        """
## 5.1. Метрики test vs baseline и контроль переобучения
"""
    )
)

new_tail.append(
    code(
        """
def report_metrics(y_true, y_pred, label):
    return {
        'label': label,
        'MAE': mean_absolute_error(y_true, y_pred),
        'RMSE': rmse(y_true, y_pred),
        'R2': r2_score(y_true, y_pred),
    }

if final_bundle['approach'] == 'direct':
    pred_tr = final_bundle['model'].predict(final_bundle['X_train'])
    pred_te = final_bundle['model'].predict(final_bundle['X_test'])
    # stage N/A
    stage_rows = []
else:
    pred_tr = final_bundle['model_s2'].predict(final_bundle['X_train_e2e'])
    pred_te = final_bundle['model_s2'].predict(final_bundle['X_test_e2e'])
    # per-stage on test
    w_hat = final_bundle['model_s1'].predict(final_bundle['X1_test'])
    stage_rows = [
        report_metrics(final_bundle['yw_test'], w_hat, 'stage1_weight_test'),
        report_metrics(y_test, pred_te, 'sequence_Age_test'),
    ]

rows = [
    report_metrics(y_train, pred_tr, 'best_train'),
    report_metrics(y_test, pred_te, 'best_test'),
    {
        'label': 'dummy_test',
        'MAE': baseline_metrics['test_MAE'],
        'RMSE': baseline_metrics['test_RMSE'],
        'R2': np.nan,
    },
] + stage_rows

metrics_df = pd.DataFrame(rows)
display(metrics_df)

print('Сравнение с baseline по Test RMSE:')
print(f\"  Dummy RMSE={baseline_metrics['test_RMSE']:.4f}\")
print(f\"  Best  RMSE={metrics_df.loc[metrics_df['label']=='best_test','RMSE'].iloc[0]:.4f}\")
print('Переобучение: Train vs Test RMSE')
print(metrics_df[metrics_df['label'].isin(['best_train','best_test'])][['label','MAE','RMSE','R2']])
"""
    )
)

new_tail.append(
    md(
        """
## 5.2. SHAP: график пчелиного роя

Для финального Age-предсказателя. `TreeExplainer` — для RF/CatBoost; для ElasticNet — `LinearExplainer`.
"""
    )
)

new_tail.append(
    code(
        """
if final_bundle['approach'] == 'direct':
    model_for_shap = final_bundle['model']
    X_shap = final_bundle['X_train']
    model_kind = final_bundle['model_name']
else:
    model_for_shap = final_bundle['model_s2']
    X_shap = final_bundle['X_train_e2e']
    model_kind = final_bundle['model_name'].split('->')[-1]

# subsample for speed
rng = np.random.default_rng(seed)
n_sample = min(400, len(X_shap))
idx = rng.choice(len(X_shap), size=n_sample, replace=False)
X_s = X_shap.iloc[idx]

if model_kind in ('rf', 'catboost'):
    explainer = shap.TreeExplainer(model_for_shap)
    shap_values = explainer(X_s)
else:
    # ElasticNet / linear
    explainer = shap.LinearExplainer(model_for_shap, X_s)
    shap_values = explainer(X_s)

plt.figure(figsize=(10, 6))
shap.plots.beeswarm(shap_values, max_display=15, show=False)
plt.title(f'SHAP bee swarm ({final_bundle[\"approach\"]}, {model_kind})')
plt.tight_layout()
plt.show()

print('Интерпретация: признаки справа вверху сильнее двигают прогноз Age; цвет — величина признака (красный — больше).')
print('Сравниваем с corr из §3.1: ожидали вклад размеров/веса; если доминирует Type_* или density — обсуждаем на защите.')
"""
    )
)

new_tail.append(
    md(
        """
## 5.3. Краткий итог

- Пул: ElasticNet, RandomForest, CatBoost; метрики MAE/RMSE/R²; primary Optuna — RMSE.
- Перебраны 4 варианта масштаба; двухэтапная без утечки true weight на e2e.
- Лучший подход выбран по CV Age; метрики test сравнены с Dummy; SHAP bee swarm построен.
"""
    )
)

# Splice: keep cells before §2.3, then new_tail
# idx_23 is current index of ## 2.3
head = nb["cells"][:idx_23]
nb["cells"] = head + new_tail

OUT.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Wrote {OUT} cells={len(nb['cells'])}")
