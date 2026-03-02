# Name: Gnalen Mara
# date: 03/01/2026
# purpose: prompt the user for pizza toppings until they enter 'quit'
while True:
    topping = input("Enter a pizza topping (or 'quit' to exit): ").strip()
    if topping.lower() == "quit":
        print("Your Pizza order is complete!")
        break
    print (f"Adding {topping} to your pizza!")