from collections import Counter, defaultdict

purchases = defaultdict(Counter)
with open("input.txt") as file:
    for line in file:
        buyer, product, quantity = line.split()
        purchases[buyer][product] += int(quantity)

for buyer in sorted(purchases):
    print(f"{buyer}:")
    products = purchases[buyer]
    for product in sorted(products):
        print(product, products[product])
