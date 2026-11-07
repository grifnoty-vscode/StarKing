
n = int(input())# Кількість слів
length = int(input()) # Довжина слів для редагування
symbol = input()  # Символ заміни

words = []

for i in range(n):
    word = input()
    
    if len(word) >= length:
        word = word[:-3] + symbol

    words.append(word)

print(words)
