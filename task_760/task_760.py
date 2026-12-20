def average_in_file(file_name):
    with open(file_name) as file:
        numbers = [float(line) for line in file]
    return sum(numbers) / len(numbers)


file_name = "input.txt"
print(f"{average_in_file(file_name):.2f}")
