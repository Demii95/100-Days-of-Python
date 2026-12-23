from game_data import data
import random
from art import logo, vs

def get_details(account):
    """Gets the details of the account"""
    name=account["name"]
    description= account["description"]
    country=account["country"]
    return f"{name}, {description}, from {country}"

def compare_followers(account):
    followers=account["follower_count"]
    return followers

user2= random.choice(data)

score=0
still_playing= True
print(logo)
while still_playing:
    user1=user2
    user2 = random.choice(data)
    while user2 == user1:
        user2 = random.choice(data)
    account_a=get_details(user1)
    account_b=get_details(user2)

    print(f"Compare A: {account_a}")
    print(vs)
    print(f"Against B: {account_b}")

    user_guess=input("Who has more followers? Type 'A' or 'B': ").lower()
    print("\n"*40)
    follower_A=compare_followers(user1)
    follower_B=compare_followers(user2)

    if (follower_A > follower_B and user_guess== "a") or (follower_A < follower_B and user_guess== "b"):
        score+=1
        print(logo)
        print(f"You're right! Current score:{score}")

        
    else:
        print(logo)
        print(f"Sorry, that's wrong. Final score: {score}")
        still_playing=False





