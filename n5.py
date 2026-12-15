def repeat(text, times=1):
    return text * times
print(repeat("ок"))
print(repeat("ок", 3))
print(repeat(times=4, text="ха"))

# Вызов repeat(times=5) выведет ошибку TypeError
# Данная команда выдает ошибку т.к. написана без аргумента text являющимся обязательным