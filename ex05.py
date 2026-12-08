#Вредные советы
n = int(input())
for _ in range(n):
    sovet = input()
    if sovet[:3] == "не " or sovet[:3] == "Не ":
        print(sovet[3:])
    else:
        print(sovet)