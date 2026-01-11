# 3. Modules/Packages: importing from other files
from store.models import PhysicalProduct, DigitalProduct
from store.operations import Order

def run_store():
    # Products
    laptop = PhysicalProduct("MacBook", 1200, 22, stock=5) # weight in kg
    ebook = DigitalProduct("Python 101", 25, "5MB") # file size
    headphones = PhysicalProduct("Headphones", 150, 12, stock=10)
    music_album = DigitalProduct("No Sign of Weakness", 10, "78MB")

    # Show catalog
    print("\n--- Available Products ---")
    for p in [laptop, ebook, headphones, music_album]:
        print(p.display_info())

    # Run Logic (Order)
    my_order = Order()
    my_order.add_item(laptop, 1)
    my_order.add_item(ebook, 2)
    my_order.add_item(headphones, 1)
    my_order.add_item(music_album, 3)

    my_order.checkout()

if __name__ == "__main__":
    run_store()