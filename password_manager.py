import string
import secrets

passwords = {}

# Load existing passwords
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd
except FileNotFoundError:
    pass


def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(chars) for _ in range(8))


while True:
    print("\n----- PERSONAL PASSWORD MANAGER -----")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter website: ")
        pwd = input("Enter password: ")

        passwords[site] = pwd

        # FIXED: consistent file name
        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Saved successfully!")

    elif choice == "2":
        if not passwords:
            print("No data found.")
        else:
            print("\nStored Passwords:")
            for site, pwd in passwords.items():
                print(f"{site} : {pwd}")

    elif choice == "3":
        print("Generated Password:", generate_password())

    elif choice == "4":
        print("Ok bye...")
        break

    else:
        print("Invalid input. Try again.")
        