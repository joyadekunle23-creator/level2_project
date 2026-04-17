
from register import register
from login import login

def main():
    while True:
        print("|=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=|")
        print("|    WELCOME TO NIKKY TECH BANK   |")
        print("|=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=|")
        print("'Where your financial dreams take shape.'")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("INVALID CHOICE! Please enter a number.")
            continue

        if choice == 1:
            register()
        elif choice == 2:
            login()
        elif choice == 3:
            print("THANKS FOR YOUR PATRONAGE! GOODBYE")
            break
        else:
            print("INVALID CHOICE! Try again")
if __name__ == "__main__":
    main()