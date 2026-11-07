numbers = input().split()
target = input().strip()

positions = [str(index + 1) for index, num in enumerate(numbers) if num == target]

if positions:
    print(" ".join(positions))
else:
    print("None")