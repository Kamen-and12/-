#Сумма большего и меньшего из трех чисел
def sum(a, b, c):
    minimum = min(a, b, c)
    maximum = max(a, b, c)
    return minimum + maximum
a = float(input("Первое число ="))
b = float(input("Второе число ="))
c = float(input("Третье число ="))
result = sum(a, b, c)
print(f"Сумма = {result}")