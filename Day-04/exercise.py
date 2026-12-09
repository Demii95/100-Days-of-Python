# Rock Paper, Scissors game
import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

user_choice=int(input("What do you choose? Choose 0 for Rock, 1 for paper or 2 for scissors "))
rps=[rock,paper,scissors]
#use randint to generate random value of a position in the list
computer_choice=random.randint(0,2)
computer_val= rps[computer_choice]
print(f"Computer chose:\n {computer_val}")

if 0 <= user_choice <=2:
    user_val=rps[user_choice]
    print(f"You chose:\n {user_val}")
else:
    print("You typed an invalid number, You lose")


if user_choice == 0 and computer_choice ==2:
    print("Rock beats Scissors, You win")
elif user_choice ==1 and computer_choice ==0:
    print("Paper beats Rock, You win")
elif user_choice ==2 and computer_choice ==1:
    print("Scissors beats Paper, You win")
elif user_choice == 0 and computer_choice ==1:
    print("Rock loses to Paper, You lose")
elif user_choice ==1 and computer_choice==2:
    print("Paper loses to Scissors, You lose")
elif user_choice ==2 and computer_choice==0:
    print("Scissors loses to Rock, You lose")
else:
    print("You picked the same thing, It's a tie")
