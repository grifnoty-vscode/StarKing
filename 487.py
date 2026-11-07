# 1. Зчитуємо рядок і робимо з нього список чисел
arr = list(map(int, input().split()))
n = len(arr)

# 2. Обробляємо випадок одного елемента або шукаємо суми сусідів
if n == 1:
    print(arr[0])
else:
    res = [arr[i - 1] + arr[(i + 1) % n] for i in range(n)]
    print(*res)