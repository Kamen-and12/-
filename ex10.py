#Фильтр
n = int(input())
for _ in range(n):
    line = input()
    if line[:4] == "####":
        continue
    elif line[:2] == "%%":
        print(line[2:])
    else:
        print(line)