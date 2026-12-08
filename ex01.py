#Шах и мат, программисты
n = int(input("Введите цифру от 1 до 9 = "))
for i in range(n, 0, -1):
    for b in range(n):
        a = chr(ord('A') + b)
        print(f"{a}{i}", end=" ")
    print()