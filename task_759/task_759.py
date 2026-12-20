def sum_numbers_in_file(file_name):
    total = 0
    with open(file_name) as file:
        for line in file:
            total += int(line)
    return total


file_name = "input.txt"
print(sum_numbers_in_file(file_name))
