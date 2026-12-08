#Слова и буквы
word = input("Введите слова = ")
a = word
b = word
while word != "стоп":
    if len(word) < len(a):
        a = word
    if len(word) > len(b):
        b = word
    word = input()
for char in a:
    if char not in b:
        print("НЕТ")
        break
else:
    print("ДА")