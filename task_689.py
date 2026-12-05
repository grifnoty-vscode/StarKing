# Завдання 689: наступний день для заданої дати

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

def next_day(day, month, year):
    max_day = days_in_month(month, year)
    if day < max_day:
        day += 1
    else:
        # Перехід на перше число наступного місяця
        day = 1
        if month < 12:
            month += 1
        else:
            # Перехід на 1 січня наступного року
            month = 1
            year += 1
    return day, month, year

# Основна частина програми
day, month, year = read_date()
day, month, year = next_day(day, month, year)
print(f"{year}-{month}-{day}")
