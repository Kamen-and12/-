def average(a, b, c=None):
    if c is None:
        return (a + b) / 2
    return (a + b + c) / 3
print(average(2, 4))
print(average(2, 4, 6))
print(average(2, 4, 0))

#сигнатура вида average(a, b, c=0) может не подойти например к average (2, 4) тем, что
#код не будет понимать передал ли пользователь c как 0 или не ввел его вообще