from abc import ABC, abstractmethod

# 1. Abstract base class for all models (Enforcing a templat)
class Product(ABC):
    def __init__(self, name, price):
        self._name = name # Encapsulaton (Protected)
        self._price = price

    @abstractmethod
    def get_total_price(self, quantity):
        pass

    @abstractmethod
    def is_available(self, quantity):
        pass

    @abstractmethod
    def reduce_stock(self, quantity):
        pass


    def display_info(self):
        return f"Product: {self._name} | Price: ${self._price:.2f}"
    
# 2. Iheriting and implementing the abstract base class
class PhysicalProduct(Product):
    shipping_fee_per_kg = 5.0  # Flat shipping cost

    def __init__(self, name, price, weight, stock):
        super().__init__(name, price)
        self.weight = float(weight)  # Additional attribute for physical products
        self._stock = int(stock) # stock tracking

    def get_total_price(self, quantity):
        total_price = (self._price * quantity) + (self.shipping_fee_per_kg * self.weight * quantity)
        return total_price

    # New methods for stock management
    def is_available(self, quantity):
        return self._stock >= quantity

    def reduce_stock(self, quantity):
        self._stock -= quantity

class DigitalProduct(Product):
    def __init__(self, name, price, file_size):
        super().__init__(name, price)
        self.file_size = file_size  # Additional attribute for digital products

    def get_total_price(self, quantity):
        total_price = self._price * quantity  # No shipping cost for digital products
        return total_price
    
    def is_available(self, quantity):
        return True  # Digital products are always available
    
    def reduce_stock(self, quantity):
        pass  # No stock reduction for digital products 