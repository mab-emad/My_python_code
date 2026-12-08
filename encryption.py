import string

alphabet = string.ascii_letters
user = input("Please type a word: ")
shift=int(input("Enter a shift number:"))
encrypted_word = ""

for letter in user:
    if letter in alphabet:
        original_position = alphabet.index(letter)
        new_position = (original_position + shift) % 26
        encrypted_word += alphabet[new_position]
    else:
        encrypted_word += letter  

print("Encrypted word:", encrypted_word)
