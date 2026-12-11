#The actual day's task was done on Reeborgs world but this is a little project I did based on what was taught
#Shopping cart game
print("Welcome to the Smart Shopping Cart")
add_item=True
cart=[]
while add_item:
    item= input("Enter an item to add to cart or type 'done' to finish\n").lower().strip()
    if item == "done":
        add_item= False
    elif item== "":
        print("Invalid item selected")
    
    else:
        cart.append(item)

print("Your shopping cart contains:")
for items in cart:
    print(items)
print(f"Total items: {len(cart)}")
