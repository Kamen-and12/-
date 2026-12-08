#Найди кота 5
n = int(input())
for line_num in range(1, n + 1):
    line = input()
    for i in range(len(line) - 2):
        if line[i:i + 3] == "кот":
            print(line_num, i + 1)
            break