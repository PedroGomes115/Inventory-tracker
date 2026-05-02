import os
import json

# Banner

print("")

def banner():
    title = "Inventory Manager"
    author = "Made by: Pedro Gomes"
    width = max(len(title), len(author)) + 10  

    print("-" * width)
    print(title.center(width))
    print(author.center(width))
    print("-" * width)
    print("")

banner()

# Load Default Database 
base_dir = os.path.dirname(os.path.abspath(__file__))
inventory_file = os.path.join(base_dir, "inventory.json")

try:
    with open(inventory_file, "r") as f:
        inventory_data = json.load(f)
except FileNotFoundError:
    print(f"Cannot find 'inventory.json' in {base_dir}")
    exit()

# Functions

def load_new_database():
    global inventory_data
    file_name = input("Enter JSON file name (example: groceries.json): ")
    try:
        with open(file_name, "r") as f:
            inventory_data = json.load(f)
            print(f"Loaded database: {file_name}")
    except FileNotFoundError:
        print("File not found.")

def show_all_items():
    for category, items in inventory_data.items():
        print(f"\nCategory: {category}")
        for item in items:
            print(f" - {item['name']} : €{item['price']}")

def search_item():
    search_term = input("Item you want to search: ").lower()
    found = False
    for category, items in inventory_data.items():
        for item in items:
            if search_term in item["name"].lower():
                print(f"Found {item['name']} in {category} - €{item['price']}")
                found = True
    if not found:
        print("Item not found.")

def filter_price():
    print("Filters: ")
    print("1. 0-10")
    print("2. 10-20")
    print("3. 20-30")
    print("4. 30-40")
    print("5. 40-50")
    filter_option = input("Option(Number): ")
    
    price_ranges = {
        "1": (0, 10),
        "2": (10, 20),
        "3": (20, 30),
        "4": (30, 40),
        "5": (40, 50)
    }

    if filter_option in price_ranges:
        min_price, max_price = price_ranges[filter_option]
        print(f"\nItems from €{min_price} to €{max_price}:")
        for category, items in inventory_data.items():
            for item in items:
                if min_price <= item["price"] <= max_price:
                    print(f"{item['name']} - €{item['price']} ({category})")
    else:
        print("Invalid filter option.")

def filter_category():
    print("Available categories:")
    for category in inventory_data.keys():
        print(f"- {category}")
    chosen_category = input("Enter category: ").lower()
    if chosen_category in inventory_data:
        print(f"\nItems in {chosen_category}:")
        for item in inventory_data[chosen_category]:
            print(f"{item['name']} - €{item['price']}")
    else:
        print("Category not found.")

def add_item():
    category = input("Enter category for the item: ").lower()
    name = input("Enter item name: ")
    try:
        price = float(input("Enter item price (€): "))
    except ValueError:
        print("Invalid price. Aborting.")
        return
    
    if category not in inventory_data:
        inventory_data[category] = []
    inventory_data[category].append({"name": name, "price": price})
    print(f"Added {name} (€{price}) to category '{category}'.")

def edit_item():
    search_term = input("Enter item name to edit: ").lower()
    found = False
    for category, items in inventory_data.items():
        for item in items:
            if search_term in item["name"].lower():
                print(f"Editing {item['name']} ({category}) - €{item['price']}")
                new_name = input("New name (leave blank to keep): ")
                new_price = input("New price (leave blank to keep): ")
                if new_name:
                    item["name"] = new_name
                if new_price:
                    try:
                        item["price"] = float(new_price)
                    except ValueError:
                        print("Invalid price. Skipped updating price.")
                print("Item updated.")
                found = True
    if not found:
        print("Item not found.")

# Menu Loop 
while True:
    print("\n--- Inventory Management Menu ---")
    print("1. Search")
    print("2. Filter by Price")
    print("3. Edit Item")
    print("4. Add Item")
    print("5. Show All Items")
    print("6. Filter by Category")
    print("7. Load New Database")
    print("8. Exit")

    option = input("Option (number): ")

    if option == "1":
        search_item()
    elif option == "2":
        filter_price()
    elif option == "3":
        edit_item()
    elif option == "4":
        add_item()
    elif option == "5":
        show_all_items()
    elif option == "6":
        filter_category()
    elif option == "7":
        load_new_database()
    elif option == "8":
        print("Exiting...")
        break
    else:
        print("Invalid option. Try again.")
