number = list(map(int, input("Ведіть числа через пробіл: ").split()))
max_count = 0
answer = 0

for x in number:
    if number.count(x) > max_count:
        max_count = number.count(x)
        answer = x
print(answer)
