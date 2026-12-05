# Завдання 659: перевірка правильності дати

def is_leap_year(year):
    # Високосний: ділиться на 4, але не на 100, або на 400
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def is_valid_date(day, month, year):
    # Кількість днів у кожному місяці
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap_year(year):
        days_in_month[1] = 29
    # Перевіряємо рік, місяць і день
    if year < 1 or month < 1 or month > 12:
        return False
    return 1 <= day <= days_in_month[month - 1]

# Введення дня, місяця та року (кожне число з нового рядка)
day = int(input())
month = int(input())
year = int(input())
print(is_valid_date(day, month, year))
