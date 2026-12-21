from art import logo
import random
answer= random.randint(1,100)
lives = 0
print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100")

def num_checker(num):
    """Checks if the number guessed is too high, too low or correct"""
    if num > answer:
        return "Too high"
    elif num < answer:
        return "Too low"
    else:
        return  "You guessed right"    
    
def check_difficulty(level):
    """Checks the difficulty level and sets the number of lives accordingly"""
    global lives
    if level == "hard":
        lives= 5
    else: 
        lives= 10

difficulty=input("Choose a difficulty. Type 'easy or 'hard': ").lower()
while difficulty != "easy" and difficulty != "hard":
    print("Invalid difficulty selected, Please pick easy or hard")
    difficulty=input("Choose a difficulty. Type 'easy or 'hard': ").lower()

check_difficulty(difficulty)

still_guessing= True
while still_guessing:
    print(f"You have {lives} attempts to guess the number")
    guess=int(input("Make a guess: "))
    checking_guess=num_checker(guess)
    print(checking_guess)
    if guess == answer:
        still_guessing= False
    elif lives > 1:
        print("Guess again")
        lives -= 1
    else:
        print(f"Game Over, You Lose\nThe correct number was {answer}")
        still_guessing= False