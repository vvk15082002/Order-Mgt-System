menu = {
    'pizza':60,
    'cold drink':30,
    'pasta':40,
    'noodle':30,
    'burgar':40,
    'sandwich':30,
    'french fries':30,
    'coffee':60,
}
#GREET

print("WELCOME")
print("What would you like to order?")

print("Menu")


print("Pizza: Rs60\nPasta: Rs:40\nFrench Fries: Rs30\nBurgar: Rs40\nSandwich: Rs30\nNoodles; Rs30\nCoffee: Rs60\nCold drink: Rs30")

order_total = 0
#60 + 30 = 90

item_1 = input("Enter the name of the item you want to order=")
if item_1 in menu:
    order_total +=  menu[item_1] #0+60
    print(f"Thank you! your item {item_1} has been added to your order")

else:
    print(f"ordered item {item_1} is not available yet")
    
another_order= input("Do you want to add another item? (Yes/No)")
if another_order == "Yes":
    item_2 = input("Enter the name of second item=")
    if item_2 in menu:
        order_total += menu[item_2] #0+40
        print(f"Thank you! your item {item_2} has been added to your order")
    else:
        print(f"ordered item (item_2) is not available yet")
    print(f"Total amount to pay {order_total}")
    
    