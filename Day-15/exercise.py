MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

penny= 0.01
dime=0.1
nickel=0.05
quarter=0.25
#print report (how many resources are left)
#check resource sufficient
#Calculate the monetary value based on the total value of coins inserted
#deduct resources from each successful transaction

def order_drink(drink_ingredient, drink_name):
    """Deduct the required ingredients from the resources and serve the drink."""
    for item in drink_ingredient:
        resources[item]-= drink_ingredient[item]
    print(f"Here is your {drink_name}. Enjoy!")

def still_has_resources(drink_ingredient):
    """Checks if there are enough resources to make the drink."""
    for item in drink_ingredient:
        if resources[item] >= drink_ingredient[item]:
            continue
        else:
            print(f"Insufficient resourcs to make {drink}")
        return False
    return True

def check_payment():
    """Calculates the total amount of money inserted by the user."""
    print("Please insert coins")
    pennies=int(input("How many pennies: "))
    dimes=int(input("How many dimes: "))
    nickels=int(input("How many nickels: "))
    quarters=int(input("How many quarters: "))
    total_paid= (pennies*0.01) + (dimes*0.1) + (nickels*0.05) + (quarters*0.25)
    return total_paid

def excess_or_insufficient(amount_paid, cost_price):
    """Checks if the amount paid is sufficient for the drink cost and calculates change if necessary."""
    global profit_made
    if amount_paid >= cost_price:
        change= round(amount_paid - cost_price,2)
        print(f"Your change is ${change}")
        profit_made+= cost_price
        return True
    else: 
        print("Insufficient amount paid, Money refunded ")
    
profit_made =0
still_ordering= True
while still_ordering:
    #use of try and except to catch invalid input and prevent errors
    try:
        take_order=input("What would you like? (espresso/latte/cappuccino): ").lower()


        if take_order == "report":
            print(f"Water: {resources['water']}ml")
            print(f"Milk: {resources['milk']}ml")
            print(f"Coffee: {resources['coffee']}g")
            print(f"Money: ${profit_made}")

        elif take_order== "off":
            still_ordering= False
            print("Turning off the machine")
        else:
            drink= MENU[take_order]
            if still_has_resources(drink["ingredients"]) == True:
                amount_paid= check_payment()
                if excess_or_insufficient(amount_paid, drink["cost"] ):
                    order_drink(drink["ingredients"], take_order)
    except KeyError:
        print("Invalid Input selected, press off to shutdowm or pick a valid drink")
        
