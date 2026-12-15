def hello(name, greeting="Здравствуйте", punctuation="!"):
    print(f"{greeting}, {name}{punctuation}")

hello("Дмитрий")
hello("Дмитрий", "Привет")
hello("Дмитрий", greeting="Здравствуйте", punctuation="...")