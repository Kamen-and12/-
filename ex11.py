#Именно та буква
message = input()
num = int(input())
letter = input()
if num < 1 or num > len(message) or len(letter) != 1:
    print("ОШИБКА")
elif message[num - 1:num] == letter:
    print("ДА")
else:
    print("НЕТ")