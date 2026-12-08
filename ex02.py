#Имя пользователя
user = input("Введите имя = ")
allowed = "abcdefghijklmnopqrstuvwxyz0123456789_"
for i in user:
    if i not in allowed:
        print("Неверный символ:", i)
        break
else:
    print("OK")