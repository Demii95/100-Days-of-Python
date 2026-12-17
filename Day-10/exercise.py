from art import logo
print(logo)

def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def divide(n1, n2):
    return n1 / n2
def multiply(n1, n2):
    return n1 * n2

operators={
    "+": add,
    "-": subtract,
    "/": divide,
    "*": multiply,
}

first_num=float(input("What's the first number?: "))
still_calculating=True

while still_calculating:
    operator=input("+\n-\n*\n/\nPick an operator: ")
    while operator not in operators:
        print("Invalid operator. Please choose from the following:")
        operator=input("+\n-\n*\n/\nPick an operator: ")
    other_num=float(input("What's the next number?: "))
    
    if operator == "/" and other_num == 0:
        print("Undefined. You cannot divide by zero.")
        first_num=float(input("What's the first number?: "))
        continue

    operation=operators[operator]
    result=round(operation(first_num, other_num),2)
    print(f"The result of {first_num} {operator} {other_num} is {result}")

    feedback=input(f"Type 'yes' to keep working with {result}, 'new' to perform another operation or done to finish: ").lower()
    if feedback == "yes":
        first_num=result
    elif feedback == "new":
        print("\n"*40)
        print(logo)
        first_num=float(input("What's the first number?: "))
    else:
        still_calculating=False
        print("Thank you for using the pythonista")


