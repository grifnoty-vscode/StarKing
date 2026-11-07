n = int(input())

# Створюємо двовимірний масив n x n, заповнений крапками '.'
matrix = [['.' for _ in range(n)] for _ in range(n)]

center = n // 2

for i in range(n):
    for j in range(n):
        # Заповнюємо середній рядок, середній стовпець та дві діагоналі
        if i == center or j == center or i == j or i + j == n - 1:
            matrix[i][j] = '*'

# Виводимо результат, розділяючи символи пропуском
for row in matrix:
    print(' '.join(row))
