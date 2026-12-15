def make_id(number, prefix="ID", width=4, separator="-"):
    formatted_num = str(number).zfill(width)
    return f"{prefix}{separator}{formatted_num}"

print(make_id(number=7))
print(make_id(number=7, prefix="NUM"))
print(make_id(number=7, separator="--", width=1))