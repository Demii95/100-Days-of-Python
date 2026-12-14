from art import logo

print(logo)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar(path, original_text, shift_amount):
    new_message=""
    if path != "encode" and path != "decode":
        print("Invalid direction chosen")
        return

    for letter in original_text:
        if letter not in alphabet:
            new_message+=letter
        else:
            pos=alphabet.index(letter)
            if path == "encode":
                new_pos=(pos + shift_amount)% len(alphabet)
            else:
                new_pos=(pos - shift_amount)% len(alphabet)

            new_letter=alphabet[new_pos]
            new_message+=new_letter
    print(f"Here's the {path}d result: {new_message}")


ciphering=True
while ciphering:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(path= direction, original_text= text, shift_amount= shift)

    go_again=input("Type 'yes' if you want to go again. Otherwise type 'no': ").lower()
    if go_again == "yes":
        continue
    else:
        print("Goodbye")
        ciphering=False
