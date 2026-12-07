#Tip Calculator
print("Welcome to the tip calculator")
total_bill=float(input("What was the total bill? $"))
tip_percentage=int(input("How much tip would you like to give? 10, 12 or 15: "))
no_of_people=int(input("How many people to split the bill "))
tip_bill= (tip_percentage/100) * total_bill
total_amount_to_pay= (total_bill + tip_bill )
amount_per_person = round(total_amount_to_pay/no_of_people, 2)
print(f"Each person should pay: ${amount_per_person}")
