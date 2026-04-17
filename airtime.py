from database import mycon

def airtime(customer_id):
    myconn = mycon()
    mycursor = myconn.cursor()

    try:
        mycursor.execute("SELECT account_number FROM accounts WHERE customer_id = %s", (customer_id,))
        account_row = mycursor.fetchone()
        if not account_row:
            print("Unable to locate your account.")
            return

        account_number = account_row[0]

        print("|================|")
        print("|    AIRTIME     |")
        print("|================|")
        print("1. MTN")
        print("2. GLO")
        print("3. AIRTEL")
        print("4. Back")

        phone = input("Kindly enter the phone Number: ")
        try:
            air = int(input("Kindly select your network: "))
        except ValueError:
            print("Invalid option. Please enter a number.")
            return

        network_dict = {1: "MTN", 2: "GLO", 3: "AIRTEL"}

        if air in [1, 2, 3]:
            ai_options = {
                1: 50,
                2: 100,
                3: 200,
                4: 500,
                5: 1000,
                6: 2000
            }

            for k, v in ai_options.items():
                print(f"{k}. ₦{v}")

            try:
                daaa = int(input("Enter any of your choice: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                return

            if daaa in ai_options:
                amount = ai_options[daaa]
                print(f"You are about to buy ₦{amount} Airtime for {phone}")
                print("1. Confirm")
                print("2. Cancel")

                try:
                    connn = int(input("Enter any of your choice: "))
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    return

                if connn == 1:
                    sql = """
                    INSERT INTO airtime_purchases
                    (account_number, phone_number, network, amount)
                    VALUES (%s, %s, %s, %s)
                    """
                    val = (account_number, phone, network_dict[air], amount)

                    mycursor.execute(sql, val)
                    mycursor.execute(
                        "INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, 'airtime', %s)",
                        (account_number, amount)
                    )
                    myconn.commit()

                    print("Purchase Successful ✅")

                elif connn == 2:
                    print("Transaction Cancelled ✋")
            else:
                print("INVALID AMOUNT")

        elif air == 4:
            return
        else:
            print("INVALID NETWORK")
    finally:
        mycursor.close()
        myconn.close()
