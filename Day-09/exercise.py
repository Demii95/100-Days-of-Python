from art import logo
print(logo)
bidding_data={}

still_bidding=True
while still_bidding:
    user_name= input("Enter your name: ")
    user_bid=int(input("Enter bidding amount: $"))
    bidding_data[user_name]=user_bid
    other_bidders=input("Are there any other bidders?, type yes or no: ").lower()
    if other_bidders== "yes":
        print("\n"*20)
    else:
        still_bidding= False
        
highest_bid=0
highest_bidder=""
for key in bidding_data:
    if bidding_data[key]> highest_bid:
        highest_bid=bidding_data[key]
        highest_bidder=key
print(f"The highest bidder is {highest_bidder} with ${highest_bid}")