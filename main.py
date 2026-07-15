
foods = []
prices = []
quantity = []
total = 0
x = 0

while True:
    foods.append(input("Food name(q to quit): "))
    if foods[-1].lower() == "q":
        print("Your shoping cart: ")
        for i in range(len(foods)-1):
            print(f"{quantity[i]} of {foods[i]}(/s)")
        print(f"Your total is: {total}")
        break
    prices.append(float(input("Food price: ")))
    quantity.append(int(input("Quantity: ")))
    total = round(total + (prices[-1] * quantity[-1]), 2)

