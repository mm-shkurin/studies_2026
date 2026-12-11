{{json
{
  "discipline": "Математические основы защиты информации",
  "title": "Лабораторная работа № 6. Методы факторизации числа",
  "student": {"name": "Шкурин Михаил Сергеевич", "course": "3", "group": "ФИТ-242", "program": "02.03.02 Фундаментальная информатика и информационные технологии"},
  "teacher": {"title": "профессор, д.ф.-м.н.", "name": "Белим С. Ю."},
  "institution": {"short": "ОмГТУ", "department": "ПМиФИ", "year": "2026"},
  "work": {"type": "Лабораторная работа", "variant": "22"}
}
}}

# АННОТАЦИЯ

Реализованы факторизация методом квадратичного решета (модули \(a\), \(b\), \(c\)) и \(\rho\)-метод с функцией \(f(x)=(x^{2}+1)\bmod m\). Для варианта 22 разложено число \(m=69841\). Программа: `factorize.py`.

# СОДЕРЖАНИЕ

# ВВЕДЕНИЕ

Цель работы — изучение методов факторизации числа (методичка, с. 39–44; отчёт — прил. 6). Вариант 22: \(m = 69841\).

# ОСНОВНАЯ ЧАСТЬ

## 1. Основные сведения

Метод квадратичного решета: строятся решёта по модулям \(a\), \(b\), \(c\); на интервале от \(\lfloor\sqrt{m}\rfloor+1\) до \((m+1)/2\) отсеиваются \(x\), для которых \(Z=x^{2}-m\) не является квадратичным вычетом. Для невычеркнутого \(x\), если \(Z=y^{2}\), делители \(p=x-y\), \(q=x+y\).

\(\rho\)-метод: \(f(x)=(x^{2}+1)\bmod m\); две последовательности \(x_{n}^{(1)}=f(x_{n-1}^{(1)})\), \(x_{n}^{(2)}=f(f(x_{n-1}^{(2)}))\); \(a_{n}=|x_{n}^{(1)}-x_{n}^{(2)}|\), \(d_{n}=\mathrm{НОД}(a_{n},m)\). При \(1<d_{n}<m\) число \(d_{n}\) — делитель.

Целозначный квадратный корень: \(h^{2}\le m<(h+1)^{2}\) («Необходимые алгоритмы», п. 3).

## 2. Результаты

\(m = 69841\).

### 2.1. Метод квадратичного решета

\(a = 3\), \(b = 5\), \(c = 7\).

\(x = 271\), \(y = 60\),

\(p = 211\), \(q = 331\).

Проверка: \(271^{2}-69841=3600=60^{2}\), \(69841=211\cdot 331\).

### 2.2. \(\rho\)-метод факторизации

Начальные члены: \(x_{0}^{(1)}=2\), \(x_{0}^{(2)}=2\).

\(n = 6\), \(a_{n} = 8440\), \(d_{n} = 211\).

\(p = 211\), \(q = 331\).

## 3. Код программы

Листинг: factorize.py

```python
M = 69841


#нод,коэффициенты Безу
def ext_gcd(a, b):
    sign_a = -1 if a < 0 else 1
    sign_b = -1 if b < 0 else 1
    a, b = abs(a), abs(b)
    x2, x1, y2, y1 = 1, 0, 0, 1
    while b > 0:
        q = a // b
        a, b = b, a - q * b
        x2, x1 = x1, x2 - q * x1
        y2, y1 = y1, y2 - q * y1
    return a, sign_a * x2, sign_b * y2


#целозначный квадратный корень: h^2 <= m < (h+1)^2
def isqrt(m):
    if m < 0:
        raise ValueError("m < 0")
    if m < 2:
        return m
    x = m
    while True:
        y = (x + m // x) // 2
        if y >= x:
            return x
        x = y


#квадратичные вычеты по модулю k
def quadratic_residues(k):
    return {(x * x) % k for x in range(k)}


#решето S_k: True — Z = x^2-m не отсеивается (квадратичный вычет)
def build_sieve(m, k):
    residues = quadratic_residues(k)
    return [((x * x - m) % k) in residues for x in range(k)]


#факторизация квадратичным решетом (модули a,b,c)
def quadratic_sieve(m, a, b, c):
    sieves = [(k, build_sieve(m, k)) for k in (a, b, c)]
    x_start = isqrt(m) + 1
    x_end = (m + 1) // 2
    for x in range(x_start, x_end + 1):
        if not all(ok[x % k] for k, ok in sieves):
            continue
        z = x * x - m
        y = isqrt(z)
        if y * y == z:
            p, q = x + y, x - y
            return x, y, min(p, q), max(p, q)
    return None


#f(x) = (x^2 + 1) mod m
def rho_f(x, m):
    return (x * x + 1) % m


def print_sieve(m, k, ok):
    residues = sorted(quadratic_residues(k))
    print(f"\nРешето S_{k} (вычеты: {residues}):")
    xs = list(range(k))
    print("x:          ", " ".join(f"{x:3}" for x in xs))
    print("x^2 mod:    ", " ".join(f"{(x * x) % k:3}" for x in xs))
    print("Z mod:      ", " ".join(f"{(x * x - m) % k:3}" for x in xs))
    print("S:          ", " ".join(f"{'  X' if not ok[x] else '   '}" for x in xs))


def run_quadratic(m, a, b, c):
    print(f"\n--- Квадратичное решето, m = {m}, a={a}, b={b}, c={c} ---")
    for k in (a, b, c):
        print_sieve(m, k, build_sieve(m, k))
    x_start = isqrt(m) + 1
    x_end = (m + 1) // 2
    print(f"\nИнтервал x: {x_start} .. {x_end}")
    for k in (a, b, c):
        print(f"  старт S_{k}: {x_start} mod {k} = {x_start % k}")
    result = quadratic_sieve(m, a, b, c)
    if result is None:
        print("Разложение не найдено.")
        return None
    x, y, p, q = result
    print(f"Найдено: x = {x}, y = {y}, z = x^2 - m = {x * x - m} = {y}^2")
    print(f"делители: x - y = {x - y}, x + y = {x + y}")
    print(f"Ответ: {m} = {p} * {q}")
    return result


#rho-метод: две последовательности, d = НОД(|x1-x2|, m)
def run_rho(m, x1_0, x2_0, max_steps=100000):
    print(f"\n--- rho-метод, m = {m}, x0_1 = {x1_0}, x0_2 = {x2_0} ---")
    print(f"f(x) = (x^2 + 1) mod {m}")
    x1, x2 = x1_0 % m, x2_0 % m
    print(f"{'n':>4} {'x1':>10} {'x2':>10} {'a_n':>10} {'d_n':>10}")
    print(f"{0:4} {x1:10} {x2:10} {'-':>10} {'-':>10}")
    for n in range(1, max_steps + 1):
        x1 = rho_f(x1, m)
        x2 = rho_f(rho_f(x2, m), m)
        a_n = abs(x1 - x2)
        d_n = ext_gcd(a_n, m)[0]
        print(f"{n:4} {x1:10} {x2:10} {a_n:10} {d_n:10}")
        if 1 < d_n < m:
            p, q = min(d_n, m // d_n), max(d_n, m // d_n)
            print(f"Результат на шаге n = {n}: d_n = {d_n}")
            print(f"Ответ: {m} = {p} * {q}")
            return n, a_n, d_n, p, q
        if d_n == m:
            print(f"На шаге n = {n}: d_n = m. Попробуйте другие начальные значения.")
            return n, a_n, d_n, None, None
    print("Превышен лимит шагов.")
    return None


#меню проверки математики
def math_check():
    while True:
        print("\nПроверка математики")
        print("1) Расширенный алгоритм Евклида")
        print("2) Целозначный квадратный корень")
        print("3) Построение квадратичного решета")
        print("4) f(x) = (x^2 + 1) mod m")
        print("5) Назад")
        choice = input("Пункт: ").strip()
        if choice == "1":
            a, b = map(int, input("a b: ").split())
            d, x, y = ext_gcd(a, b)
            print(f"НОД = {d}, x = {x}, y = {y}")
        elif choice == "2":
            n = int(input("n: "))
            h = isqrt(n)
            print(f"isqrt = {h}")
        elif choice == "3":
            m, k = map(int, input("m k: ").split())
            print_sieve(m, k, build_sieve(m, k))
        elif choice == "4":
            x, m = map(int, input("x m: ").split())
            fx = rho_f(x, m)
            print(f"f(x) = {fx}, f(f(x)) = {rho_f(fx, m)}")
        elif choice == "5":
            break
        else:
            print("Некорректный ввод.")


#вариант 22: оба метода (по умолчанию a,b,c=3,5,7 и x0=2,2)
def run_variant():
    print(f"\nВариант 22: m = {M}")
    a, b, c = map(int, input("Модули решёт a b c (например 3 5 7): ").split())
    qs = run_quadratic(M, a, b, c)
    x1_0, x2_0 = map(int, input("\nНачальные x0_1 x0_2 (например 2 2): ").split())
    rho = run_rho(M, x1_0, x2_0)
    if qs and rho and rho[3] is not None:
        print(f"\nСводка: решето {qs[2]}*{qs[3]}, rho на шаге {rho[0]} -> {rho[3]}*{rho[4]}")


def menu():
    while True:
        print("\nГлавное меню")
        print("1. Проверка математики")
        print("2. Факторизация (вариант 22)")
        print("3. Пример методички (m = 667)")
        print("4. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            math_check()
        elif choice == "2":
            run_variant()
        elif choice == "3":
            run_quadratic(667, 3, 5, 7)
            run_rho(667, 2, 2)
        elif choice == "4":
            break
        else:
            print("Некорректный ввод.")


def main():
    menu()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError, ValueError):
        print("\nРабота программы завершена.")
```

# ЗАКЛЮЧЕНИЕ

Число варианта 22 разложено обоими методами: \(69841=211\cdot 331\). Отчёт оформлен по прил. 6.

# СПИСОК ЛИТЕРАТУРЫ

- Белим С. Ю. Математические основы защиты информации: методические указания. Омск: ОмГТУ, 2023. С. 39–44, 55.
- Необходимые алгоритмы для МОЗИ26. Расширенный алгоритм Евклида; целозначный квадратный корень.
