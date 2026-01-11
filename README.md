# Smart Inventory Management System

## Project Overview
The **Smart Inventory Management System** is a Python backend application designed to demonstrate core Object-Oriented Programming (OOP) principles: **Abstraction, Inheritance, Polymorphism, and Modularization**.

The system simulates a store that sells both **physical products** (e.g., laptops, headphones) and **digital products** (e.g., e-books, music albums). It automatically processes orders, applies shipping costs where applicable, and manages inventory stock correctly based on product type.


## Key Features
- Supports **Physical Products** with:
  - Shipping cost calculation
  - Stock tracking and validation
- Supports **Digital Products** with:
  - No shipping cost
  - Infinite stock availability
- Automatically calculates order totals
- Uses polymorphism so the order system works with any product type
- Clean modular structure using Python packages


## Project Structure

```bash
inventory_project
│
├── main.py                # The entry point (runs the program)
│
└── store/                 # Application Package
    ├── __init__.py        # package initializer
    ├── models.py          # Contains Product, PhysicalProduct, DigitalProduct
    └── operations.py      # Contains the Order class
```



## OOP Concepts Applied

### 1. Abstraction
- The `Product` class is an **Abstract Base Class (ABC)**.
- It enforces implementation of:
  - `get_total_price(quantity)`
  - `is_available(quantity)`
  - `reduce_stock(quantity)`

This guarantees that all product types follow the same interface.


### 2. Inheritance
- `PhysicalProduct` and `DigitalProduct` inherit from the `Product` base class.
- Shared attributes (`_name`, `_price`) and behavior are reused efficiently.


### 3. Polymorphism
- The `Order` class interacts with products **only through the `Product` interface**.
- Pricing and stock logic are resolved at runtime:
  - Physical products apply shipping and reduce stock
  - Digital products apply no shipping and have infinite stock
- The `Order` class does not need to know the product type.


### 4. Encapsulation
- Sensitive attributes such as `_name`, `_price`, and `_stock` are marked as **protected**.
- Product internals are accessed only through class methods.


### 5. Modularization
- The project is split into multiple files:
  - `models.py` for data structures
  - `operations.py` for business logic
  - `main.py` for execution
- This improves readability, scalability, and maintainability.


## How Stock Management Works
- **Physical Products**
  - Have a `_stock` attribute
  - Availability is checked before adding to cart
  - Stock is reduced only after successful checkout

- **Digital Products**
  - Always return available
  - Do not reduce stock (infinite supply)

This behavior is implemented using polymorphism.


## How to Run the Project

1. Ensure Python3 is installed
2. Navigate to the project root directory
3. Run: 
    ```bash
    python main.py
    ```
#### The program will:

- Display available products
- Add selected items to an order
- Print a receipt with item totals and a grand total

#### Example output
```bash
    --- Available Products ---
Product: MacBook | Price: $1200.00
Product: Python 101 | Price: $25.00
Product: Headphones | Price: $150.00
Product: No Sign of Weakness | Price: $10.00
--- Receipt ---
Product: MacBook | Price: $1200.00 | Quantity: 1 | Total: $1310.00        
Product: Python 101 | Price: $25.00 | Quantity: 2 | Total: $50.00
Product: Headphones | Price: $150.00 | Quantity: 1 | Total: $210.00       
Product: No Sign of Weakness | Price: $10.00 | Quantity: 3 | Total: $30.00
Grand Total: $1600.00
