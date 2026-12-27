from turtle import st

from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


menu=Menu()
coffee_maker=CoffeeMaker()
money_machine=MoneyMachine()


still_want_coffee=True
while still_want_coffee:
    drinks=menu.get_items()
    user_choice= input(f"What would you like to take: {drinks}: ").lower()

    if user_choice=="report":
        coffee_maker.report()
        money_machine.report()
    elif user_choice=="off":
        print("Thanks for using the Coffee Machine")
        still_want_coffee=False
    else:
        available=menu.find_drink(user_choice)
        if available is None:
            continue
        if coffee_maker.is_resource_sufficient(available):
            if money_machine.make_payment(available.cost):
                coffee_maker.make_coffee(available)

        
    


