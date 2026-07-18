"""
Password Generator & Strength Checker
CodeVedX Python Programming Internship - Project 2

Generates random passwords based on user preferences and also checks
how strong a given password is.
"""

import random
import string


def generate_password(length, use_upper, use_lower, use_digits, use_special):
    char_pool = ""

    if use_upper:
        char_pool += string.ascii_uppercase
    if use_lower:
        char_pool += string.ascii_lowercase
    if use_digits:
        char_pool += string.digits
    if use_special:
        char_pool += "!@#$%^&*()_+-=[]{}"

    if char_pool == "":
        print("You need to select at least one character type!")
        return None

    # make sure at least one char from each selected type is included
    password_chars = []

    if use_upper:
        password_chars.append(random.choice(string.ascii_uppercase))
    if use_lower:
        password_chars.append(random.choice(string.ascii_lowercase))
    if use_digits:
        password_chars.append(random.choice(string.digits))
    if use_special:
        password_chars.append(random.choice("!@#$%^&*()_+-=[]{}"))

    # fill up the rest randomly
    remaining = length - len(password_chars)
    for _ in range(remaining):
        password_chars.append(random.choice(char_pool))

    random.shuffle(password_chars)
    return "".join(password_chars)


def check_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    special_chars = "!@#$%^&*()_+-=[]{}"
    if any(c in special_chars for c in password):
        score += 1
    else:
        feedback.append("Add at least one special character (!@#$ etc).")

    # rate based on score out of 6
    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"

    return rating, score, feedback


def generate_menu():
    print("\n--- Generate a Password ---")

    while True:
        try:
            length = int(input("Enter desired password length (min 4): "))
            if length < 4:
                print("Length should be at least 4.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    print("Which character types do you want to include?")
    use_upper = input("Uppercase letters? (y/n): ").lower() == "y"
    use_lower = input("Lowercase letters? (y/n): ").lower() == "y"
    use_digits = input("Numbers? (y/n): ").lower() == "y"
    use_special = input("Special characters? (y/n): ").lower() == "y"

    password = generate_password(length, use_upper, use_lower, use_digits, use_special)

    if password:
        print(f"\nGenerated password: {password}")
        rating, score, feedback = check_strength(password)
        print(f"Strength: {rating} ({score}/6)")


def check_menu():
    print("\n--- Check Password Strength ---")
    password = input("Enter a password to check: ")

    rating, score, feedback = check_strength(password)
    print(f"\nStrength: {rating} ({score}/6)")

    if feedback:
        print("Suggestions to improve:")
        for f in feedback:
            print(f" - {f}")
    else:
        print("This is a strong password, good job!")


def show_menu():
    print("\n========= PASSWORD GENERATOR & STRENGTH CHECKER =========")
    print("1. Generate a Password")
    print("2. Check Password Strength")
    print("3. Exit")
    print("===========================================================")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            generate_menu()
        elif choice == "2":
            check_menu()
        elif choice == "3":
            print("Thanks for using Password Generator. Stay secure!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
