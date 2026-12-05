# Завдання 690: попередній день для заданої дати

def read_date():
    # Зчитуємо день, місяць і рік з одного рядка
    day, month, year = map(int, input().split())
    return day, month, year

def is_leap_year(year):
    # Високосний: ділиться на 4, але не на 100, або на 400
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def days_in_month(month, year):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    # У високосному році в лютому 29 днів
    if month == 2 and is_leap_year(year):
        return 29
    return days[month - 1]

def previous_day(day, month, year):
    if day > 1:
        # Звичайний випадок: віднімаємо один день
        day -= 1
    elif month > 1:
        # Перше число місяця: беремо останній день попереднього місяця
        month -= 1
        day = days_in_month(month, year)
    else:
        # 1 січня: переходимо на 31 грудня попереднього року
        year -= 1
        month = 12
        day = 31
    return day, month, year

# Основна частина програми
day, month, year = read_date()
day, month, year = previous_day(day, month, year)
print(f"{year}-{month}-{day}")
