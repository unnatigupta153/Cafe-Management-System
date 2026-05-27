menu = {
    "Pizza" : 99,
    "Pasta" : 89,
    "Burger": 79,
    "Latte" : 130,
    "Coffee" : 90
}

order_Total = 0

print("WELCOME TO OUR CAFE\n")

print("Menu ->")
print("Pizza : Rs99\nPasta : Rs89\nBurger : Rs79\nLatte : Rs130\nCoffee : Rs90\n")

print("Please give your order...")

order1 = input("Enter your order : ")
if order1 in menu:
    print("Your order is accepeted!\n")
    order_Total += menu[order1]
else:
    print("Sorry, we don't have this item in our menu.\n")

print("Do you want to add something else?")
if input() == "yes":
    order2  = input("Please Enter..\n")
    if order2 in menu:
        order_Total += menu[order2]
        print(f"Your total bill is {order_Total}\n")
        print("Thank You")
    else:
        print("Sorry, we don't have this second item in our menu.\n")
        print(f"Your total bill is {order_Total}\n")
        print("Thank You")
    
else:
    order_Total = menu[order1]
    print(f"Your total bill is {order_Total}\n")
    print("Thank You")
    
    
