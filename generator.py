import string 
import secrets

pool= string.ascii_letters + string.digits + string.punctuation

def generate_password():
    while True:
        try:
            length=int(input("Enter password length (min 8):"))
            if length < 8:
                print("minimum length is 8 for security!")
                continue
            break
        except ValueError:
            print("Invalid! please enter a number!")
            continue
    
    password_letters=[]
    for i in range(length):
        char = secrets.choice(pool)
        password_letters.append(char)

    password = ''.join(password_letters)
    return password

def main():
    print("=" * 35)
    print(" DECODELABS PASSWORD GENERATOR")
    print("=" * 35)
     
    while True:
        print("\nwhat do you want to do?")
        print("1. Generate password")
        print("2. Exit")
        choice = input("\nEnter choice (1/2):")

        if choice=="1":
            password = generate_password()
            print("\n" + "=" * 35)
            print(f" Your password: {password}")
            print(f" Length:{ len(password)} characters")
            print("=" * 35)
        elif choice == "2":
            print("Goodbye! stay secure!🔐")
            break
        else:
            print("Invalid choice!")
if __name__== "__main__":
    main()