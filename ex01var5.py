def get_words(text, n):
    res = []
    for word in text.split(" + "):
        if len(word) % n == 0:
            res.append(word.upper())
    return res

def main():
    s = input()
    n = int(input())
    words = get_words(s, n)
    print(", ".join(words))

main()