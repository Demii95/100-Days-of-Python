#Hangman Game
from hangman_art import stages, logo
from hangman_words import word_list
import random

print(logo)
chosen_word= random.choice(word_list)
placeholder=""

for i in chosen_word:
    placeholder+="_"
print(placeholder)

guessed_letter=[]
lives=6
while True:
    display=""
    print(f"You have {lives} lives left")
    guess= input("Guess a letter in the word: ").lower()

    if guess in guessed_letter:
        print(f"You have already guessed {guess}")
        continue #skips the iteration and starts next one
    #Tracks guessed letters and prevents duplicates
    guessed_letter.append(guess)

    for letter in chosen_word:
        if letter == guess:
            display+=letter
            
        elif letter in guessed_letter:
            display+=letter
        
        else: 
            display+="_"
    print(display)

    if guess not in chosen_word:
        print(f"You guessed {guess} incorrectly, You lose a life")
        lives-=1
        print(stages[lives])
        if lives == 0:
            print(f"The word was {chosen_word}, You Lose")
            break

    if "_" not in display:
        print("You Win")
        break
