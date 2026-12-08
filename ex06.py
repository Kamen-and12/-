#Анонс новости
max_len = int(input())
n = int(input())
for _ in range(n):
    title = input()
    if len(title) > max_len:
        print(title[:max_len - 3] + "...")
    else:
        print(title)