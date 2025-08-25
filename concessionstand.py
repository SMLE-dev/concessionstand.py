menu = {"pizza": 150.00,
        "popcorn": 200.00,
        "chips": 120.00,
        "soda": 70.00,
        "fries": 100.00,
        "bhajia": 150.00,
        "lemonade": 80.00,
        "pretzel": 90.00}

cart = []
total = 0

print("------MENU------")
for key, value in menu.items():
    print(f"{key:10}: Ksh{value:.2f}")
print("--------------------------------")

while True:
    food = input("Select an item 'q' to quit: ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Total is: ksh{total:.2f}")