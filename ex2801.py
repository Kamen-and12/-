#номер 28 на странице 75 через цикл
text = input("Введите русский текст: ").lower()[:200]
alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
counts = {}

for char in text:
    if char in alphabet:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1

for letter in alphabet:
    if letter in counts:
        c = counts[letter]
        if 2 <= c % 10 <= 4 and not (12 <= c % 100 <= 14):
            word = "раза"
        else:
            word = "раз"
        print(f"{letter} — {c} {word}")