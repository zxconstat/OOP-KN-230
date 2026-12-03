from pathlib import Path
from random import randint
from tempfile import TemporaryDirectory
import keyword

print("1. Типи даних")
a = "змінна з текстом"
a1 = "a"
b = 1
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]
d = {"a": "Слово", "b": 1, a: b}
e = ("a", a)
try:
    a + b
except TypeError as error:
    print(f"TypeError: {error}")
f = {"ss", a + str(b)}
for value in (a, a1, b, b1, c, d, e, f):
    print(type(value).__name__, "→", value if not isinstance(value, set) else sorted(value))

print("\n2. Константи й ключові слова")
print(True, False, None)
print(f"Константа в f-рядку: {True}")
print(", ".join(keyword.kwlist))

print("\n3. Вбудовані функції")
print(abs(-12.5), f"є рівним {abs(12.5)}", "→", abs(-12.5) == abs(12.5))
print("len:", len(c), "max:", max([4, 7, 2]))

print("\n4. Цикли")
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Цикл завершився без break.")
for value in (2, 5, 8):
    if value % 2 == 0:
        print("Перший парний:", value)
        break
countdown = 3
while countdown > 0:
    print("Відлік:", countdown)
    countdown -= 1

print("\n5. Розгалуження")
def describe_flag(flag):
    return f"Значить А={flag}" if flag else "Але може бути що А={}".format(flag)

print("Випадковий вибір:", describe_flag(randint(0, 1)))
for flag in (0, 1):
    print("Перевірка:", describe_flag(flag))
for score in (45, 75, 95):
    if score >= 90:
        level = "відмінно"
    elif score >= 60:
        level = "зараховано"
    else:
        level = "потрібна підготовка"
    print(score, level)
for value in (4, 7):
    print(value, "парне" if value % 2 == 0 else "непарне")

print("\n6. Обробка винятків")
divisor = 0
try:
    print("Що буде якщо", 10 / divisor, "?")
except ZeroDivisionError as error:
    print("Перехоплено:", error)
finally:
    print("Демонстрацію ділення завершено.")
try:
    int("Іван")
except ValueError as error:
    print("Перехоплено:", error)
finally:
    print("Демонстрацію перетворення завершено.")

print("\n7. Контекстні менеджери")
readme = Path(__file__).with_name("README.md")
assert readme.is_file()
with open(readme, "r", encoding="utf-8") as file:
    for index, line in enumerate(file):
        if index == 2:
            break
        print(f"{index})> {line.rstrip()}")
print("README закрито:", file.closed)
with TemporaryDirectory() as directory:
    note = Path(directory) / "note.txt"
    with open(note, "w", encoding="utf-8") as file:
        file.write("Привіт, Python!")
    print("Файл існує:", note.is_file(), note.read_text(encoding="utf-8"))
print("Тимчасову папку прибрано:", not note.exists())

print("\n8. Функції та lambda")
def a_b_func(a, b):
    return a, b

this_is_lambda = lambda first, age: f"Цей код написав: {first}, Мені {age:10d} років"
print("Функція:", a_b_func.__name__, "lambda:", this_is_lambda.__name__)
print(this_is_lambda("Іван", 100_000))
print(this_is_lambda(*a_b_func("a", 1)))
tasks = [("Markdown", 2), ("Python", 1)]
print("Сортування:", sorted(tasks, key=lambda task: task[1]))

print("\n9. Приклад від ChatGPT")
scores = {"GitHub": 80, "Python": 92, "ООП": 55}
passed = [topic for topic, score in scores.items() if score >= 60]
print("Зараховано:", ", ".join(passed))
