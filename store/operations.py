class Order:
    def __init__(self):
        self.cart = []

    def add_item(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        
        if not product.is_available(quantity):
            raise ValueError(f"{product._name} out of stock")
                            
        self.cart.append((product, quantity))

    def checkout(self):
        total = 0
        print("--- Receipt ---")
        for entry in self.cart:
            product, quantity = entry
            
            # Polymorphism in action: We call get_total_price on different product types
            # if it's PhysicalProduct or DigitalProduct, the object decides
            cost = product.get_total_price(quantity)
            total += cost
            print(f"{product.display_info()} | Quantity: {quantity} | Total: ${cost:.2f}")

        print(f"Grand Total: ${total:.2f}")

        # reduce stock for physical products
        for entry in self.cart:
            product, quantity = entry
            product.reduce_stock(quantity)

        self.cart.clear()
        return total