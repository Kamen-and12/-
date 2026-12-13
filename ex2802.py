#номер 28 на странице 75 через функцию
def count_letters_register(text):
    text = text.lower()
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    for letter in alphabet:
        count = text.count(letter)
        if count > 0:
            if 2 <= count % 10 <= 4 and not (12 <= count % 100 <= 14):
                word = "раза"
            else:
                word = "раз"
            print(f"{letter} — {count} {word}")
user_text = input("Введите русский текст: ")[:200]
count_letters_register(user_text)