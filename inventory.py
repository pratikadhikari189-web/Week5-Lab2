itemID = 1000

def calculate_total_value(price,quantity):
    return price*quantity

def add_inventory_id():
    global itemID
    itemID += 1
    itemName= input("Enter the name of item: ")
    quantity=int(input("Enter the quantity: "))
    price= int(input("Enter the price of item: $"))
    totalPrice=calculate_total_value(price,quantity)
    return totalPrice,itemName,quantity,price

totalPrice, itemName, quantity, price = add_inventory_id()


print(f"Item :{itemName}")
print(f"Item Id: {itemID}")
print(f"Quanitity: {quantity}")
print(f"Price: ${price}")
print(f"Total Price: ${totalPrice}")


inventory = {
    1000: {"quantity": 50, "price": 4.00},
    1001: {"quantity": 20, "price": 15.50}
}

def update_inventory(item_id):

    if item_id in inventory:
        print("Updating Inventory Item:\n")
    try:
        new_qty = int(input(f"Item ID: {item_id}\nNew Quantity: "))
        new_price = float(input("New Price per Item: $"))
        inventory[item_id]["quantity"] = new_qty
        inventory[item_id]["price"] = new_price
        print(f"\nInventory Updated: Item ID {item_id} has been updated to Quantity {new_qty} and Price {new_price:.2f}")
    except ValueError:
        print("Error: Please enter valid numbers for quantity and price.")
    else:
        print(f"Error: Item ID {item_id} was not found in the system.")


update_inventory(1000)