# Завдання 627: перевірка парності числа

def print_parity(number):
    # Якщо остача від ділення на 2 дорівнює 0 - число парне
    if number % 2 == 0:
        print(True)
    else:
        print(False)

# Введення числа та виклик функції
number = int(input())
print_parity(number)
