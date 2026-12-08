#Project Treasure Island

print("Welcome to Treasure Island\nYour mission is to find the treasure.")
choice1= input("You're at a cross road. Where do you want to go? Type 'left' or 'right': ").lower()
if choice1 == "left":
    print("You made it to the next stage")

    choice2 = input("You are at a river bank, do you want to swim or wait: ").lower()
    if choice2 == "wait":
        print("A boat came to pick you up ")
        
        choice3= input("You are at the treasure island, Treasure is behind either red, blue or yellow door, choose one: ").lower()
        if choice3== "yellow":
            print("You found the treasure, You Win")
        elif choice3== "red":
            print("Burned by fire, Game over")
        elif choice3== "blue":
            print("Devoured by beasts, Game over")
        else:
            print("Invalid door chosen, Game over")
    else:
        print("You got eaten by sharks\nGame Over")
        
elif choice1== "right":
    print("You drowned in quicksand\nGame Over")
else:
    print("Invalid decision made, choose left or right")

    

