import random
import string

saved_passwords = {}

def generate_password(length):
    characters = string.digits + string.punctuation + string.ascii_letters
    password = "".join(random.choice(characters) for _ in range(length))
    return password

print("1->Generate Password")
print("2->List of Saved Passwords")
print("3->Exit")
def menu():
    while True:
        try:
            choice = int(input('Enter Your Choice[1/2/3] : '))
        except (ValueError):
            print("Error : Enter a valid Value")

        if choice == 1:
            try:
                length = int(input('Enter required password length : '))
                if length < 6:
                    print(" Password too short! Use at least 6 characters.")
                    continue
                name = input('Where your going to use this : ')
                password = generate_password(length)
                saved_passwords[name] = password
                print(f"Your Password was created : {password}")
            except (ValueError):
                print(" Error: Please enter a number.")
                continue
        elif choice == 2:
            for plc, pwd in saved_passwords.items():
                print(f"{plc} : {pwd}")
        else:
            print("Your existing from this Application")
            break

menu()