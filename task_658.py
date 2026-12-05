# Завдання 658: статистика опадів за рік

MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

def rainfall_statistics(rainfall):
    # Загальний обсяг і середньомісячне значення опадів
    total = sum(rainfall)
    average = total / len(rainfall)
    # Найбільше та найменше значення опадів
    max_value = max(rainfall)
    min_value = min(rainfall)
    # Назви місяців за індексом значення у списку
    max_month = MONTHS[rainfall.index(max_value)]
    min_month = MONTHS[rainfall.index(min_value)]
    return total, average, (max_value, max_month), (min_value, min_month)

# Введення опадів за 12 місяців в одному рядку
rainfall = list(map(float, input().split()))
print(rainfall_statistics(rainfall))
