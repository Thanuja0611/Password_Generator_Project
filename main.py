from password_generator import generate_password
from strength_checker import check_strength

while True:
    print("\n1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        length = int(input("Enter password length: "))
        password = generate_password(length)
        print("Generated Password:", password)

    elif choice == "2":
        password = input("Enter your password: ")
        result = check_strength(password)
        print("Password Strength:", result)

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")