class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.product_id}. {self.name} - {self.price:.2f}")


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_to_cart(self, product, quantity):
        if product.product_id in self.items:
            self.items[product.product_id]["quantity"] += quantity
        else:
            self.items[product.product_id] = {
                "product": product,
                "quantity": quantity,
            }

    def display_cart(self):
        if not self.items:
            print("\nYour cart is empty.")
            return

        print("\n--- Your Cart ---")
        for entry in self.items.values():
            prod = entry["product"]
            qty = entry["quantity"]
            line_total = prod.price * qty
            print(f"{prod.name} x {qty} = {line_total:.2f}")

    def calculate_final_pricing(self):
        return sum(
            entry["product"].price * entry["quantity"]
            for entry in self.items.values()
        )


def display_products(products):
    print("\n--- Available Products ---")
    for product in products.values():
        product.display()



def shop(products):
    cart = ShoppingCart()

    while True:
        display_products(products)
        print("\nOptions:")
        print("Enter a Product ID to add to cart")
        print("Enter 'v' to view cart")
        print("Enter 'c' to checkout and get final pricing")

        choice = input("Your choice: ").strip()

        if choice == "v":
            cart.display_cart()

        elif choice == "c":
            if not cart.items:
                print("Cart is empty. Add at least one item before checkout.")
                continue

            cart.display_cart()
            final_total = cart.calculate_final_pricing()
            print("-" * 28)
            print(f"Final Price: {final_total:.2f}")
            print("Thank you for shopping!")
            break

        else:
            try:
                prod_id = int(choice)
            except ValueError:
                print("Invalid input. Enter a valid Product ID, 'v', or 'c'.")
                continue

            if prod_id not in products:
                print("Product ID not found.")
                continue

            try:
                qty = int(input(f"Enter quantity for {products[prod_id].name}: "))
                if qty <= 0:
                    print("Quantity must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid quantity. Enter a whole number.")
                continue

            cart.add_to_cart(products[prod_id], qty)
            print(f"Added {qty} x {products[prod_id].name} to cart.")


def main():
    products = {
        1: Product(1, "Wireless Mouse", 799.0),
        2: Product(2, "Mechanical Keyboard", 2499.0),
        3: Product(3, "USB-C Hub", 1299.0),
        4: Product(4, "Laptop Stand", 999.0),
    }

    shop(products)


if __name__ == "__main__":
    main()