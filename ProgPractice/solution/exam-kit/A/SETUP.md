# Окружение в VS Code

Как собрать венв, поставить пакеты, подключить окружение к ноутбуку и работать в нём.

Файл зависимостей лежит в корне комплекта:

`exam-kit/requirements.txt`

Список разрешённых библиотек: `exam-kit/libraries_demo.csv`.

Венв создают на том компьютере, где работают. Папку `.venv` с другого ПК не копируют. То же окружение дальше используют модули В и С.

Лекция 1: зафиксировать версию Python, импорты и версии библиотек (`pip list --format=freeze`).

---

## Что должно получиться

1. В VS Code открыта папка `exam-kit`.
2. Рядом с `requirements.txt` появилась папка `.venv`.
3. В `.venv` стоят пакеты из `requirements.txt`.
4. У ноутбука справа вверху выбрано ядро `.venv`.
5. Ячейка с `import pandas` выполняется без ошибки.

---

## 1. Подготовить VS Code

1. Установить VS Code, если его ещё нет.
2. Открыть VS Code.
3. Слева нажать значок расширений (квадратики) или `Ctrl+Shift+X`.
4. Найти и установить:
   - **Python** (издатель Microsoft);
   - **Jupyter** (издатель Microsoft).
5. Если Python 3 ещё не установлен, поставить его с сайта python.org. На Windows при установке включить галочку **Add python.exe to PATH**.

---

## 2. Открыть папку комплекта

1. В VS Code: **File → Open Folder…** (`Файл → Открыть папку…`).
2. Выбрать папку `exam-kit` — ту, где лежат `requirements.txt`, `00_CHEATSHEET.md` и папки `A`, `B`, `C`.
3. Если VS Code спросит, доверять ли авторам папки, подтвердить доверие. Иначе терминал и ноутбуки могут быть ограничены.

После открытия слева в проводнике должны быть видны `requirements.txt` и `A/SETUP.md`.

---

## 3. Открыть терминал VS Code

1. Меню **Terminal → New Terminal** (`Терминал → Создать терминал`) или `` Ctrl+` ``.
2. Внизу появится терминал.
3. Проверить, что терминал открыт в `exam-kit`: в проводнике слева открыта эта папка, в терминале можно выполнить `dir` (Windows) или `ls` (Linux / macOS) и увидеть `requirements.txt`.

Если `requirements.txt` не видно, выполнить переход в папку комплекта командой `cd` и снова проверить список файлов.

---

## 4. Проверить Python

В терминале VS Code:

Windows:

```text
python --version
```

Должна появиться строка `Python 3.…`. Если команда не находится:

```text
py --version
```

Linux / macOS:

```bash
python3 --version
```

Дальше в командах Windows используется `python`. Если сработала только `py` или только `python3`, подставить эту команду вместо `python`.

---

## 5. Собрать венв

В том же терминале, из папки `exam-kit`:

Windows:

```text
python -m venv .venv
```

Linux / macOS:

```bash
python3 -m venv .venv
```

Слева в проводнике VS Code должна появиться папка `.venv`.

Можно собрать венв и через VS Code без ручной команды: `Ctrl+Shift+P` → **Python: Create Environment** → **Venv** → выбрать Python 3. VS Code создаст `.venv` в открытой папке. После этого всё равно нужно поставить пакеты (шаг 7).

---

## 6. Включить венв

Windows, терминал VS Code:

```text
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

В начале строки терминала обычно появляется `(.venv)`.

Если PowerShell пишет, что запуск сценариев запрещён, один раз выполнить:

```text
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

затем снова `.venv\Scripts\activate`.

После включения проверить:

```text
python -c "import sys; print(sys.executable)"
```

В напечатанном пути должна быть папка `.venv`.

---

## 7. Поставить зависимости из requirements.txt

Венв должен быть включён, терминал — в папке `exam-kit`, где лежит `requirements.txt`.

```text
python -m pip install -r requirements.txt
```

Дождаться окончания установки. Нужен интернет.

Проверка, что пакеты встали в этот венв:

```text
python -c "import pandas, sklearn, matplotlib; print('ok')"
```

Должно напечататься `ok`.

Список версий для отчёта:

```text
pip list --format=freeze
```

---

## 8. Выбрать интерпретатор VS Code

1. `Ctrl+Shift+P`.
2. Выполнить **Python: Select Interpreter**.
3. Выбрать Python из папки `.venv`.
4. Посмотреть строку состояния внизу справа: там должен быть Python из `.venv`.

Если `.venv` нет в списке: **Enter interpreter path…** и указать файл:

- Windows: `.venv\Scripts\python.exe` внутри `exam-kit`;
- Linux / macOS: `.venv/bin/python` внутри `exam-kit`.

Файл можно выбрать через обзор папок, полный путь вручную набирать не обязательно.

---

## 9. Подключить венв к ноутбуку

1. В проводнике VS Code открыть нужный ноутбук:
   - рецепт модуля А: `A/recipes.ipynb`;
   - каркас сдачи: `A/Report_A.ipynb`;
   - позже так же `B/Report_B.ipynb` и `C/Report_C.ipynb`.
2. Справа вверху ноутбука нажать **Select Kernel** (`Выбрать ядро`).
3. Если нужного пункта нет, нажать **Select Another Kernel…**.
4. Выбрать **Python Environments**.
5. Выбрать окружение `.venv`.
6. Справа вверху должно отображаться имя `.venv`, а не другой Python.

Ядро выбирают для каждого ноутбука отдельно: `Report_A.ipynb`, `recipes.ipynb`, затем ноутбуки модулей В и С.

---

## 10. Пользоваться ноутбуком

1. Щёлкнуть по ячейке кода.
2. Запустить её кнопкой ▶ слева от ячейки или `Shift+Enter`.
3. `Shift+Enter` запускает ячейку и переходит к следующей.
4. Чтобы выполнить весь ноутбук сверху вниз: вверху ноутбука **Run All**.
5. Сохранить: `Ctrl+S`.
6. Новая ячейка кода: **+ Code**. Новая текстовая ячейка: **+ Markdown**.

Первая проверка после выбора ядра:

```python
import sys
import pandas as pd

print(sys.executable)
print(pd.__version__)
```

Смотреть:

- в пути есть `.venv`;
- версия pandas печатается без ошибки `ModuleNotFoundError`.

Если ядро выбрано верно, дальше можно открывать `A/README.md`, брать функции пункта и запускать код в `Report_A.ipynb`.

На экзамене сдача модуля А — заполненный `Report_[N].ipynb`. Файл `Report_A.ipynb` из комплекта — каркас: его копируют или переименовывают в `Report_[N].ipynb`, где `N` — номер рабочего места.

---

## 11. Что записать в отчёт

В начале отчёта, до пункта 1.1:

```python
import sys
import pandas as pd
import numpy as np
import sklearn

print(sys.version)
print(sys.executable)
print(pd.__version__)
print(np.__version__)
print(sklearn.__version__)
```

Seed указать явно, например `SEED = 42`. Версии можно взять из `pip list --format=freeze`.

Фраза: «Работа выполнена в виртуальном окружении Python … . Основные библиотеки: pandas …, numpy …, scikit-learn … . Зерно генератора: … .»

---

## 12. Модуль С: запуск дашборда из VS Code

1. Открыть терминал VS Code.
2. Включить венв, если в строке нет `(.venv)`.
3. Перейти в папку приложения:

Windows:

```text
cd C
```

Linux / macOS:

```bash
cd C
```

Терминал при этом должен быть внутри `exam-kit`. Если открыт весь репозиторий, сначала перейти в `exam-kit`, затем в `C`.

4. Запустить:

```text
python -m streamlit run app_template.py
```

5. Откроется браузер с дашбордом. Остановить сервер в терминале: `Ctrl+C`.

---

## Если что-то не так

- `python` не находится — проверить `py` или `python3`, перезапустить VS Code после установки Python.
- `requirements.txt` не находится — открыта не папка `exam-kit` или терминал стоит в другой папке.
- Нет пункта **Select Kernel** — не установлено расширение Jupyter, либо открыт не файл `.ipynb`.
- `ModuleNotFoundError` — пакеты ставили без включённого `.venv`, либо у ноутбука выбрано другое ядро. Повторить шаги 6–9.
- В проводнике нет `.venv` — команда создания венва не выполнилась; повторить шаг 5.
- VS Code предлагает установить `ipykernel` — согласиться, это пакет из `requirements.txt`.
