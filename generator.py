# ==========================================
# Project: Password Generator
# Developed by: Tazmeen Iram
# Internship Project - DecodeLabs
# ==========================================

# Import modules required for password generation
import string
import secrets

# Create a pool of characters containing:
# - Uppercase and lowercase letters
# - Numbers
# - Special symbols
pool = string.ascii_letters + string.digits + string.punctuation


def generate_password():
    """
    Function to generate a secure random password.

    The user specifies the password length.
    Minimum password length is 8 characters for better security.
    """

    while True:
        try:
            # Get desired password length from the user
            length = int(input("Enter password length (min 8): "))

            # Validate minimum length requirement
            if length < 8:
                print("Minimum length is 8 for security!")
                continue

            break

        except ValueError:
            # Handle invalid (non-numeric) input
            print("Invalid! Please enter a number!")
            continue

    # List used to store randomly selected characters
    password_letters = []

    # Generate password one character at a time
    for i in range(length):

        # Select a secure random character from the pool
        char = secrets.choice(pool)

        # Add character to password list
        password_letters.append(char)

    # Join all characters into a single string
    password = ''.join(password_letters)

    return password


def main():
    """
    Main function that controls the menu-driven interface.

    Features:
    1. Generate a secure password
    2. Exit the application
    """

    # Application header
    print("=" * 35)
    print(" DECODELABS PASSWORD GENERATOR ")
    print("=" * 35)

    while True:

        # Display menu options
        print("\nWhat do you want to do?")
        print("1. Generate Password")
        print("2. Exit")

        # Take user choice
        choice = input("\nEnter choice (1/2): ")

        # Generate password
        if choice == "1":

            password = generate_password()

            # Display generated password
            print("\n" + "=" * 35)
            print(f"Your Password: {password}")
            print(f"Length: {len(password)} characters")
            print("=" * 35)

        # Exit application
        elif choice == "2":
            print("Goodbye! Stay secure! 🔐")
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice!")


# Program execution starts here
if __name__ == "__main__":
    main()
