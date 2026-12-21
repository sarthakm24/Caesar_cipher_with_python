import string

characters = list(
    string.ascii_lowercase
    + string.ascii_uppercase
    + string.digits
    + string.punctuation
)

def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""

    if encode_or_decode == "decode":
        shift_amount *= -1

    for letter in original_text:

        if letter not in characters:
            output_text += letter
            continue
        shifted_position = characters.index(letter) + shift_amount
        shifted_position %= len(characters)
        output_text += characters[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")

should_continue = True

while should_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n")
    shift = int(input("Type the shift number:\n"))

    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)

    restart = input(f"Type 'yes' if you want to go again.Otherwise, type 'no'").lower()
    if restart == "no":
        should_continue = False
        print("Cryptography ended")

