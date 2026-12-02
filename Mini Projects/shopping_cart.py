# Dictionary of products: name and price
products = {
    "Apple": 10000,
    "Redmi": 15000,
    "Samsung": 20000,
    "Oppo": 25000,
    "Vivo": 30000,
    "IQOO": 35000,
    "Nokia": 40000,
}

# Empty list to store the names of products added to the cart
cart = []


# Show all items in the cart and the total price
def show_cart():
    if len(cart) == 0:
        print("Cart is empty.")
    else:
        total = 0
        for item in cart:
            print("-", item, ":", products[item])
            total = total + products[item]
        print("Total:", total)


# Add a product to the cart
def add_to_cart():
    name = input("Enter product name: ")
    # strip() removes extra spaces, title() makes the first letter capital
    name = name.strip()
    name = name.title()
    # title() turns IQOO into Iqoo, so we change it back
    if name == "Iqoo":
        name = "IQOO"
    # Check if the product is in the dictionary
    if name in products:
        cart.append(name)
        print(name, "added to cart.")
    else:
        print(name, "is not available.")


# Remove a product from the cart
def remove_from_cart():
    name = input("Enter product name to remove: ")
    name = name.strip()
    name = name.title()
    if name == "Iqoo":
        name = "IQOO"
    # Check if the product is in the cart
    if name in cart:
        cart.remove(name)
        print(name, "removed from cart.")
    else:
        print(name, "is not in the cart.")


# Menu loop: keeps running until the user chooses Exit
running = True
while running == True:
    print()
    print("Available Products:", products)
    print("1. Show Cart")
    print("2. Add Product to Cart")
    print("3. Remove Product from Cart")
    print("4. Exit")

    # try/except stops the program from crashing if the user types letters
    try:
        choice = int(input("Enter your choice (1-4): "))
    except ValueError:
        print("Please enter a number.")
        continue

    if choice == 1:
        show_cart()
    elif choice == 2:
        add_to_cart()
    elif choice == 3:
        remove_from_cart()
    elif choice == 4:
        print("Exiting...")
        running = False
    else:
        print("Invalid choice. Try again.")