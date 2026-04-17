from database import mycon

def login():
    myconn = mycon()
    mycursor = myconn.cursor()

    print("===============================")
    print("      WELCOME TO NIKKY BANK")
    print("===============================")

    attempts = 3
    try:
        while attempts > 0:
            account = input("Enter your account number: ")
            pin = input("Enter your pin: ")

            # 1. VERIFY LOGIN (Check if account and pin match in 'customers' table)
            query = "SELECT customer_id FROM customers WHERE account_number = %s AND pin = %s"
            mycursor.execute(query, (account, pin))
            user = mycursor.fetchone()

            if user:
                print("\n>>> Login Successful!")

                # Transaction Loop
                while True:
                    print("\n---- TRANSACTION MENU ----")
                    print("1. Check Balance")
                    print("2. Deposit")
                    print("3. Transfer")
                    print("4. Withdraw")
                    print("5. Buy Data/Airtime")
                    print("6. Logout")

                    choice = input("Enter your choice: ")

                    # CHECK BALANCE
                    if choice == "1":
                        mycursor.execute("SELECT balance FROM accounts WHERE account_number = %s", (account,))
                        res = mycursor.fetchone()
                        if res:
                            print(f"Current Balance: ₦{res[0]:,.2f}")

                    # DEPOSIT
                    elif choice == "2":
                        try:
                            amount = float(input("Enter amount to deposit: "))
                            if amount > 0:
                                mycursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_number = %s", (amount, account))
                                mycursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, 'deposit', %s)", (account, amount))
                                myconn.commit()
                                print(f"Successfully deposited ₦{amount:,.2f}")
                            else:
                                print("Amount must be positive.")
                        except ValueError:
                            print("Invalid input. Please enter a number.")

                    # TRANSFER
                    elif choice == "3":
                        try:
                            receiver = input("Enter receiver account number: ")
                            bank_name = input("Enter receiver bank name: ")
                            amount = float(input("Enter amount: "))

                            mycursor.execute("SELECT balance FROM accounts WHERE account_number = %s", (account,))
                            row = mycursor.fetchone()
                            if not row:
                                print("Unable to find your account balance.")
                                continue

                            current_bal = row[0]
                            if amount <= 0:
                                print("Amount must be positive.")
                                continue

                            if current_bal >= amount:
                                mycursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_number = %s", (amount, account))

                                if bank_name.lower() == "nikky bank":
                                    mycursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_number = %s", (amount, receiver))

                                mycursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, 'transfer', %s)", (account, amount))
                                myconn.commit()
                                print(f"Transfer of ₦{amount:,.2f} successful.")
                            else:
                                print("Insufficient funds.")
                        except ValueError:
                            print("Invalid input.")

                    # WITHDRAW
                    elif choice == "4":
                        try:
                            amount = float(input("Enter amount to withdraw: "))
                            if amount <= 0:
                                print("Amount must be positive.")
                                continue

                            mycursor.execute("SELECT balance FROM accounts WHERE account_number = %s", (account,))
                            row = mycursor.fetchone()
                            if not row:
                                print("Unable to find your account balance.")
                                continue

                            current_bal = row[0]
                            if current_bal >= amount:
                                mycursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_number = %s", (amount, account))
                                mycursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, 'withdrawal', %s)", (account, amount))
                                myconn.commit()
                                print(f"Successfully withdrew ₦{amount:,.2f}")
                            else:
                                print("Insufficient funds.")
                        except ValueError:
                            print("Invalid input. Please enter a number.")
                    # BUY DATA/AIRTIME
                    elif choice == "5":
                        from airtime import airtime
                        from data import data

                        while True:
                            print("\n1. Buy Airtime")
                            print("2. Buy Data")
                            print("3. Back")

                            sub_choice = input("Enter your choice: ")

                            if sub_choice == "1":
                                airtime(user[0])  # Pass customer_id to airtime function
                            elif sub_choice == "2":
                                data(user[0])  # Pass customer_id to data function
                            elif sub_choice == "3":
                                break
                            else:
                                print("Invalid choice. Please try again.")  

                    # LOGOUT
                    elif choice == "6":
                        print("Thank you for banking with Nikky Bank!")
                        return

                    else:
                        print("Invalid choice. Please try again.")

            else:
                attempts -= 1
                print(f"Invalid Account or PIN. {attempts} attempts remaining.")

        print("Account locked temporarily due to failed attempts.")

    finally:
        mycursor.close()
        myconn.close()

# Call the function
if __name__ == "__main__":
    login()