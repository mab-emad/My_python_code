
import string

alph = string.ascii_lowercase

def Encrypt(message, shift):
    encrypted = ""

    for x in message:
        if x.lower() in alph:
            original_position = alph.index(x.lower())
            new_position = (original_position + shift) % 26
            new_word = alph[new_position]

            if x.isupper():
                new_word = new_word.upper()

            encrypted += new_word

        else:
            encrypted += x

    return encrypted


def Decrypt(message, shift):
    decrypted = ""

    for x in message:
        if x.lower() in alph:
            decrypt_word = alph.index(x.lower())
            real_position = (decrypt_word - shift) % 26
            real_word = alph[real_position]

            if x.isupper():
                real_word = real_word.upper()

            decrypted += real_word

        else:
            decrypted += x

    return decrypted


user = input("""Welcome to the Encryption Program!
How can I help you?
1_Encrypt a message.
2_Decrypt a message.
Type the number please: """)

user_message = input("Please enter the message: ")
user_shift = int(input("Type the shift: "))

if user == "1":
    print(Encrypt(user_message, user_shift))

elif user == "2":
    print("The original message after decryption is:")
    print(Decrypt(user_message, user_shift))

else:
    print("Please type 1 or 2")
