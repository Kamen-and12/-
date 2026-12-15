def decorate(text, symbol="*", length=20):
    if len(text) >= length:
        return text
    background = symbol * length
    start = (length - len(text)) // 2
    return background[:start] + text + background[start + len(text):]

print(decorate("PYTHON"))
print(decorate("КОД", symbol="-", length=11))
print(decorate("СЛИШКОМ ДЛИННЫЙ ТЕКСТ", length=10))