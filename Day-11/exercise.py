#Blackjack
import random
from art import logo

def deal_card():
    """Returns a random card from the deck"""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card= random.choice(cards)
    return card

def calculate_score(cards):
    """Takes a list of cards and calculates its sum """
    total_score= sum(cards)
    if total_score == 21 and len(cards) == 2:
        return 0
    while total_score >21 and 11 in cards:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(u_score, comp_score):
    if u_score > 21:
        return "You went over. You lose"
    elif comp_score > 21:
        return "Opponent went over. You win"
    elif u_score == comp_score:
        return "Draw"
    elif comp_score == 0:
        return "Lose, opponent has Blackjack"
    elif u_score == 0:
        return "Win with a Blackjack"
    elif u_score > 21:
        return "You went over. You lose"
    elif comp_score > 21:
        return "Opponent went over. You win"
    elif u_score > comp_score:
        return "You win"
    else:
        return "You lose"
    
def play_blackjack():
    print(logo)
    user_cards=[]
    computer_cards=[]
    computer_score= None
    user_score = None

    for i in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    game_over= False
    while not game_over:
        user_score= calculate_score(user_cards)
        computer_score= calculate_score(computer_cards)
        print(f"Your cards:{user_cards}")
        if user_score==0 or computer_score==0 or user_score>21:
            game_over= True
        else:
            another_card=input("Type y to draw another card or n to pass: ").lower()
            if another_card == "y":
                user_cards.append(deal_card())
            else:
             game_over= True
             
    if user_score != 0 and user_score <= 21:
        while computer_score !=0 and computer_score < 17 :
            computer_cards.append(deal_card())
            computer_score= calculate_score(computer_cards)
    comparison= compare(user_score, computer_score)
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(comparison)

play_blackjack()

while True:
    still_playing= input("Do you want to play again? Type 'y' for yes or 'n' for no: ").lower()
    if still_playing == "y":
        print("\n"*30)
        play_blackjack()
    else:
        print("Thanks for playing!")
        break