{{json
{
  "discipline": "Математические основы защиты информации",
  "title": "Лабораторная работа № 5. Криптоанализ шифра RSA",
  "student": {"name": "Шкурин Михаил Сергеевич", "course": "3", "group": "ФИТ-242", "program": "02.03.02 Фундаментальная информатика и информационные технологии"},
  "teacher": {"title": "профессор, д.ф.-м.н.", "name": "Белим С. Ю."},
  "institution": {"short": "ОмГТУ", "department": "ПМиФИ", "year": "2026"},
  "work": {"type": "Лабораторная работа", "variant": "22"}
}
}}

# АННОТАЦИЯ

Выполнена атака на RSA через факторизацию модуля методом пробного деления: восстановлен закрытый ключ и расшифровано сообщение варианта 22. Программа: `rsa_crack.py`.

# СОДЕРЖАНИЕ

# ВВЕДЕНИЕ

Цель работы — исследование стойкости RSA к атаке на факторизацию модуля (методичка, с. 36–38; отчёт — прил. 5). Вариант 22: открытый ключ \((e, n) = (251, 77173)\), шифр-текст \(C = 37325\).

# ОСНОВНАЯ ЧАСТЬ

## 1. Основные сведения

Факторизация числа \(n\): методом пробного деления перебираются делители от 2 до \(\sqrt{n}\); меньший множитель \(p\) даёт \(q = n / p\).

Функция Эйлера:

$$\varphi(n) = (p - 1)(q - 1)$$

Формула закрытого ключа по известному открытому:

$$d = e^{-1} \bmod \varphi(n)$$

Расшифрование:

$$M = C^{d} \bmod n$$

## 2. Результаты

Параметр \(n = 77173\).

Открытый ключ шифрования \(e = 251\).

Факторизация числа \(n\): \(p = 229\), \(q = 337\) (\(77173 = 229 \cdot 337\)).

\(\varphi(n) = 228 \cdot 336 = 76608\).

Закрытый ключ шифрования \(d = 49139\).

Шифр-текст: \(C = 37325\).

Открытый текст: после \(M = C^{d} \bmod n = 2322\) по таблице замен (коды 23 и 22) получено «нм».

Проверка: \(M^{e} \bmod n = 2322^{251} \bmod 77173 = 37325 = C\).

## 3. Код программы

Листинг: rsa_crack.py

```python
ALPHABET = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
CODE_TO_CHAR = {str(10 + i): ch for i, ch in enumerate(ALPHABET)}
CODE_TO_CHAR["99"] = " "
E, N, C = 251, 77173, 37325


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

#обратный элемент
def inverse(a, m):
    d, x, _ = ext_gcd(a, m)
    if d != 1:
        return None
    return x % m

#бинарное возведение в степень: a^k mod n
def powmod(a, k, n):
    b, a = 1, a % n
    while k:
        if k % 2 == 0:
            k //= 2
            a = (a * a) % n
        else:
            k -= 1
            b = (b * a) % n
    return b

#целочисленный квадратный корень (для верхней границы пробного деления)
def isqrt(m):
    x = m
    while True:
        y = (x + m // x) // 2
        if y >= x:
            return x
        x = y

#факторизация пробным делением: перебор 2…√n
def trial_division(n):
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d, n // d
    return None

#цифры -> текст (таблица замен 10…41, пробел 99)
def digits_to_text(digits):
    if not digits or len(digits) % 2 or not digits.isdigit():
        return None
    return "".join(CODE_TO_CHAR.get(digits[i:i + 2], "?") for i in range(0, len(digits), 2))

#меню проверки математики
def math_check():
    while True:
        print("\nПроверка математики")
        print("1) Расширенный алгоритм Евклида")
        print("2) Обратный элемент")
        print("3) Бинарное возведение в степень")
        print("4) Целочисленный квадратный корень")
        print("5) Факторизация пробным делением")
        print("6) Назад")
        choice = input("Пункт: ").strip()
        if choice == "1":
            a, b = map(int, input("a b: ").split())
            d, x, y = ext_gcd(a, b)
            print(f"НОД = {d}, x = {x}, y = {y}")
        elif choice == "2":
            a, m = map(int, input("a m: ").split())
            inv = inverse(a, m)
            print("не существует" if inv is None else f"обратный = {inv}")
        elif choice == "3":
            a, k, n = map(int, input("a k n: ").split())
            print(f"результат = {powmod(a, k, n)}")
        elif choice == "4":
            n = int(input("n: "))
            print(f"isqrt = {isqrt(n)}")
        elif choice == "5":
            n = int(input("n: "))
            factors = trial_division(n)
            print("не разложено" if factors is None else f"{n} = {factors[0]} * {factors[1]}")
        elif choice == "6":
            break
        else:
            print("Некорректный ввод.")

#криптоанализ варианта: факторизация n -> d -> расшифрование C
def run_variant():
    print(f"\nВариант 22: (e, n) = ({E}, {N}), C = {C}")
    print("1. Факторизация n")
    p, q = trial_division(N)
    print(f"n = {N} = {p} * {q}")
    phi = (p - 1) * (q - 1)
    print(f"phi(n) = {phi}")

    print("2. Закрытый ключ")
    d = inverse(E, phi)
    print(f"(d, n) = ({d}, {N})")

    print("3. Расшифрование")
    m = powmod(C, d, N)
    print(f"M = {m}")
    print(f"проверка M^e mod n = {powmod(m, E, N)}")
    print(f"открытый текст: \"{digits_to_text(str(m))}\"")


def menu():
    while True:
        print("\nГлавное меню")
        print("1. Проверка математики")
        print("2. Криптоанализ шифра RSA (вариант 22)")
        print("3. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            math_check()
        elif choice == "2":
            run_variant()
        elif choice == "3":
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

Модуль варианта 22 разложен пробным делением, закрытый ключ восстановлен, сообщение расшифровано. Отчёт оформлен по прил. 5.

# СПИСОК ЛИТЕРАТУРЫ

- Белим С. Ю. Математические основы защиты информации: методические указания. Омск: ОмГТУ, 2023. С. 36–38, 54.
- Необходимые алгоритмы для МОЗИ26. Расширенный алгоритм Евклида; бинарное возведение в степень; целочисленный квадратный корень.
