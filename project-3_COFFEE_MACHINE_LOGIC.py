MENU = {
    "espresso": {"ingredients": {"water": 50, "coffee": 18}, "cost": 1.5},
    "latte": {"ingredients": {"water": 200, "milk": 150, "coffee": 24}, "cost": 2.5},
    "cappuccino": {"ingredients": {"water": 250, "milk": 100, "coffee": 24}, "cost": 3.0},
}

resources = {"water": 300, "milk": 200, "coffee": 100, "money": 0}

while True:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if choice == "no":
        break

    elif choice == "report":
        for key in resources:
            print(f"{key}: {resources[key]}")

    elif choice in MENU:
        enough = True
        for item in MENU[choice]["ingredients"]:
            if MENU[choice]["ingredients"][item] > resources[item]:
                print(f"Sorry there is not enough {item}.")
                enough = False
                break

        if enough:
            print("Insert the coins.")
            total = int(input("How many quarters: ")) * 0.25
            total += int(input("How many dimes: ")) * 0.10
            total += int(input("How many nickels: ")) * 0.05
            total += int(input("How many pennies: ")) * 0.01
            total = round(total, 2)

            if total < MENU[choice]["cost"]:
                print("Sorry, that's not enough money.")
                print(f"Refund: ${total:.2f}")
            else:
                change = round(total - MENU[choice]["cost"], 2)
                print(f"Here is ${change:.2f} in change.")
                resources["money"] += MENU[choice]["cost"]
                for item in MENU[choice]["ingredients"]:
                    resources[item] -= MENU[choice]["ingredients"][item]
                print(f"Here is your {choice}. Enjoy!")

    else:
        print("Invalid option, choose again!")

print("Thanks for using our coffee machine.")