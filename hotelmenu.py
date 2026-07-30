menu = {
    'Pizza': 50,
    'Pasta': 40,
    'Burger': 60,
    'Coffee':80,
    'Salad' : 70,
}

print("Welcome to our resturant")
print(" Pizza: Rs50\n Pasta: Rs40\n Burger:Rs60\n Coffee:Rs80\n Salad: Rs70")

order_total = 0

item_1 = input("Enter the name of item you want to order = ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order")

else:
    print(f"ordered item {item_1} is not available yet!")  

another_order = input("Do you want to add another item? (yes/no) ")  
if another_order == "yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order")
    else:
        print(f"ordered item {item_2} is not available!")

    
print(f"The total amount of items to pay is {order_total}")        

