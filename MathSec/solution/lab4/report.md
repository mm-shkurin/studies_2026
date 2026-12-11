{{json
{
  "discipline": "Математические основы защиты информации",
  "title": "Лабораторная работа № 4. Шифрование с открытым ключом. Алгоритм RSA",
  "student": {"name": "Шкурин Михаил Сергеевич", "course": "3", "group": "ФИТ-242", "program": "02.03.02 Фундаментальная информатика и информационные технологии"},
  "teacher": {"title": "профессор, д.ф.-м.н.", "name": "Белим С. Ю."},
  "institution": {"short": "ОмГТУ", "department": "ПМиФИ", "year": "2026"},
  "work": {"type": "Лабораторная работа", "variant": "22"}
}
}}

# АННОТАЦИЯ

Реализован алгоритм RSA: генерация не менее трёх пар открытого и закрытого ключа для простых \(p\) и \(q\) варианта 22, шифрование и расшифрование текстовой строки. Используются расширенный алгоритм Евклида и бинарное возведение в степень. Программа: `rsa.py`.

# СОДЕРЖАНИЕ

# ВВЕДЕНИЕ

Цель работы — реализация шифрования с открытым ключом по алгоритму RSA (методичка, с. 32–35; отчёт — прил. 4). Вариант 22: \(p = 197\), \(q = 349\).

# ОСНОВНАЯ ЧАСТЬ

## 1. Основные сведения

Формула зашифрования:

$$C = M^{e} \bmod n$$

Формула расшифрования:

$$M = C^{d} \bmod n$$

Связь открытого и закрытого ключа:

$$e \cdot d \equiv 1 \pmod{\varphi(n)}, \quad \varphi(n) = (p - 1)(q - 1)$$

Таблица замен русского алфавита: А…Я → 10…41, пробел → 99. Блоки сообщения \(M < n\); блок не начинается с цифры 0.

## 2. Результаты

Параметр \(n = p \cdot q = 197 \cdot 349 = 68753\), \(\varphi(n) = 68208\).

Три пары ключей (генерация с `random.seed(22)` в пункте «Вариант 22»):

1. Открытый ключ \(e = 3097\). Закрытый ключ \(d = 43321\).
2. Открытый ключ \(e = 6511\). Закрытый ключ \(d = 22303\).
3. Открытый ключ \(e = 41873\). Закрытый ключ \(d = 23393\).

Для демонстрации шифрования выбрана пара № 1.

Открытый текст: проверка шифра

Числовое представление: `2526241215262010993418302610`

Блоки открытого текста:

\(M_1 = 25262\), \(M_2 = 41215\), \(M_3 = 2620\), \(M_4 = 10993\), \(M_5 = 41830\), \(M_6 = 2610\)

Шифр-текст (блоки \(C_i\)):

\(C_1 = 5716\), \(C_2 = 9507\), \(C_3 = 20463\), \(C_4 = 11028\), \(C_5 = 64033\), \(C_6 = 9413\)

После расшифрования получены те же блоки \(M_i\) и исходный текст «проверка шифра».

## 3. Код программы

Листинг: rsa.py

```python
import random

ALPHABET = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
CHAR_TO_CODE = {ch: str(10 + i) for i, ch in enumerate(ALPHABET)}
CHAR_TO_CODE[" "] = "99"
CODE_TO_CHAR = {code: ch for ch, code in CHAR_TO_CODE.items()}
P, Q = 197, 349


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

#генерация пар открытый/закрытый ключ (e,n)/(d,n)
def generate_keys(p, q, count=3):
    n, phi = p * q, (p - 1) * (q - 1)
    pairs, used = [], set()
    while len(pairs) < count:
        e = random.randint(2, phi - 1)
        if e in used or ext_gcd(e, phi)[0] != 1:
            continue
        d = inverse(e, phi)
        if d is None or d == e:
            continue
        used.add(e)
        pairs.append(((e, n), (d, n)))
    return pairs

#текст -> цифры по таблице замен (А=10…Я=41, пробел=99)
def text_to_digits(text):
    text = text.lower().replace("ё", "е")
    return "".join(CHAR_TO_CODE[ch] for ch in text if ch in CHAR_TO_CODE)

#цифры -> текст
def digits_to_text(digits):
    if not digits or len(digits) % 2 or not digits.isdigit():
        return None
    return "".join(CODE_TO_CHAR.get(digits[i:i + 2], "?") for i in range(0, len(digits), 2))

#разбиение на блоки M < n без ведущего 0
def split_blocks(digits, n):
    blocks, i = [], 0
    while i < len(digits):
        j = i + 1
        while j <= len(digits) and int(digits[i:j]) < n:
            j += 1
        end = j - 1
        if end <= i:
            return None
        while end < len(digits) and digits[end] == "0":
            end -= 1
            if end <= i:
                return None
        blocks.append(int(digits[i:end]))
        i = end
    return blocks

#меню проверки математики (Евклид, обратный, степень)
def math_check():
    while True:
        print("\nПроверка математики")
        print("1) Расширенный алгоритм Евклида")
        print("2) Обратный элемент")
        print("3) Бинарное возведение в степень")
        print("4) Назад")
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
            break
        else:
            print("Некорректный ввод.")

#шифрование и расшифрование строки (вариант 22)
def run_variant():
    random.seed(22)
    n = P * Q
    pairs = generate_keys(P, Q, 3)
    print(f"\nВариант 22: p = {P}, q = {Q}, n = {n}, phi(n) = {(P - 1) * (Q - 1)}")
    for i, (pub, priv) in enumerate(pairs, 1):
        print(f"Пара {i}: открытый {pub}, закрытый {priv}")

    text = input("\nОткрытый текст (русские буквы и пробел): ")
    digits = text_to_digits(text)
    if not digits:
        print("Нет допустимых символов.")
        return

    idx = int(input("Номер пары (1-3): ")) - 1
    pub, priv = pairs[idx]
    blocks = split_blocks(digits, n)
    print(f"Цифры: {digits}")
    print("Блоки M:", blocks)
    cipher = [powmod(m, pub[0], n) for m in blocks]
    print("Блоки C:", cipher)
    plain = [powmod(c, priv[0], n) for c in cipher]
    print("После дешифрования M:", plain)
    print("Текст:", digits_to_text("".join(str(m) for m in plain)))


def menu():
    while True:
        print("\nГлавное меню")
        print("1. Проверка математики")
        print("2. Шифрование и дешифрование (вариант 22)")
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
    except (KeyboardInterrupt, EOFError, ValueError, IndexError):
        print("\nРабота программы завершена.")
```

# ЗАКЛЮЧЕНИЕ

Для варианта 22 построены три корректные пары ключей RSA (\(e \cdot d \equiv 1 \pmod{\varphi(n)}\)) и выполнен round-trip шифрования русской строки. Отчёт оформлен по прил. 4.

# СПИСОК ЛИТЕРАТУРЫ

- Белим С. Ю. Математические основы защиты информации: методические указания. Омск: ОмГТУ, 2023. С. 32–35, 53.
- Необходимые алгоритмы для МОЗИ26. Расширенный алгоритм Евклида; бинарное возведение в степень.
