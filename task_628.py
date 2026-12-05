# Завдання 628: друк парних чисел із послідовності

def print_even_numbers(numbers):
    even_numbers = []
    # Відбираємо лише парні числа
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    # Друкуємо знайдені числа через пробіл
    print(*even_numbers)

# Введення послідовності чисел в одному рядку
numbers = list(map(int, input().split()))
print_even_numbers(numbers)
