"""
Password Generator Module
Generates secure passwords with customizable options and strength analysis.
"""
import random 
import string
import pyperclip
import os
import re

def get_user_choices():
    """Get password preferences from user (length, character types)."""
    while True: 
        try:
            password_length = int(input("Enter the length you want for the password: "))
        
        except ValueError:
            print("ERROR! Please enter a valid number.")
            continue

        if password_length < 6 or password_length > 50:
            print("ERROR! Please enter a number between 6 and 50. ")
            continue


        include_uppercase = input("Include uppercase letters? (yes/no): ").lower().strip() == "yes"
        include_special = input("Include special characters? (yes/no): ").lower().strip() == "yes"
        include_numbers = input("Include numbers? (yes/no): ").lower().strip() == "yes"

        return{
            "length": password_length,
            "uppercase": include_uppercase,
            "special": include_special,
            "numbers": include_numbers
        }


def create_pool(choices):
    """Create character pool based on user choices. Always includes lowercase letters."""
    pool = string.ascii_lowercase
    if choices["uppercase"]:
        pool += string.ascii_uppercase
    if choices["special"]:
        pool += string.punctuation
    if choices["numbers"]:
        pool += string.digits
    return pool
    
def password_generator(pool, choices):
    """
    Generate a password ensuring at least one character from each selected type.
    Strategy: First add required character types, then fill remaining length, then shuffle.
    """
    # Ensure at least one character from each selected type
    required_characters = []
    if choices["uppercase"]:
        required_characters.append(random.choice(string.ascii_uppercase))
    if choices["special"]:
        required_characters.append(random.choice(string.punctuation))
    if choices["numbers"]:
        required_characters.append(random.choice(string.digits))

    # Fill remaining length with random characters from the pool
    remaining_length = choices["length"] - len(required_characters)
    for _ in range(remaining_length):
        required_characters.append(random.choice(pool))

    # Shuffle to randomize position of required characters
    random.shuffle(required_characters)
    str_password = "".join(required_characters)
    return str_password


def password_strength(password):
    """
    Analyze password strength based on length and character variety.
    Returns: "Strong", "Medium", or "Weak"
    """
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_number = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    # Score is number of character types present (max 3)
    score = sum([has_upper, has_number, has_special])
    if length >= 12 and score == 3:
        return "Strong"
    elif length >= 8 and score >= 2:
        return "Medium"
    else:
        return "Weak"
    
def save_to_file(password):
    """
    Save password to file. Only passwords with 30+ characters can be saved.
    Sanitizes purpose string to prevent filesystem issues.
    """
    if len(password) >= 30:
        folder = "Passwords"
        if not os.path.exists(folder):
            os.makedirs(folder)
        
        purpose = input("What is this password for? (default: 'password') ").strip()
        if purpose == "":
            purpose = "password"

        # Remove invalid filesystem characters to prevent errors
        safe_purpose =  re.sub(r'[<>:"/\\|?*]', '_', purpose)

        full_path = os.path.join(folder, "password.txt") 
        with open(full_path, "a") as f:
            f.write(f"{purpose} : {password}\n")

        print(f"Password saved to {full_path}")

    else:
        print("You cannot save your password in a file! It must be 30 or more characters.")

def copy_to_clipboard(password):
    """Copy password to system clipboard using pyperclip library."""
    try:
        pyperclip.copy(password)
        print("Password copied to clipboard!")
    except Exception:
        print("pyperclip module not found or failed. Cannot copy.")

def go_back():
    """Ask the user if they want to go back. Returns True if 'back', False otherwise."""
    back = input("=== Type 'back' to return t the main menu or press Enter to make another password ===").strip().lower()

    if back == "back":
        print("\n=== Going back ===")
        return True
    return False

def main():
    """Main password generator loop."""
    print("=== Welcome to the Password Generator ===\n")
    while True:
        choices = get_user_choices()
        pool = create_pool(choices)
        password = password_generator(pool, choices)

        print(f"\nGenerated password: {password}")
        print(f"Password strength: {password_strength(password)}")

        if len(password) >= 30 and input("Save password to file? (yes/no): ").lower().strip() == "yes":
            save_to_file(password)
        if input("Copy password to clipboard? (yes/no): ").lower().strip() == "yes":
            copy_to_clipboard(password)

        if go_back():
            print("\n=== Exiting Password Generator ===")
            break
        print("\n--- Generating another password ---\n")

if __name__ == "__main__":
    main()