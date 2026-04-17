from database import mycon

def data(customer_id):
    myconn = mycon()
    mycursor = myconn.cursor()

    try:
        while True:
            print("======================")
            print("      BUY DATA        ")
            print("======================")
            print("1. Daily Plan")
            print("2. Weekly Plan")
            print("3. Monthly Plan")
            print("4. Back")

            plan_type = input("Select what you want: ")

            plans = {
                '1': {
                    1: {"size": "50MB", "price": 50, "valid": "1 day"},
                    2: {"size": "100MB", "price": 100, "valid": "1 day"},
                    3: {"size": "250MB", "price": 200, "valid": "1 day"},
                    4: {"size": "1GB", "price": 350, "valid": "1 day"}
                },
                '2': {
                    1: {"size": "350MB", "price": 300, "valid": "7 days"},
                    2: {"size": "750MB", "price": 500, "valid": "7 days"},
                    3: {"size": "1.5GB", "price": 1000, "valid": "7 days"},
                    4: {"size": "5GB", "price": 1500, "valid": "7 days"}
                },
                '3': {
                    1: {"size": "1.5GB", "price": 1000, "valid": "30 days"},
                    2: {"size": "5GB", "price": 3500, "valid": "30 days"},
                    3: {"size": "10GB", "price": 5000, "valid": "30 days"}
                }
            }

            if plan_type in plans:
                print("\nAvailable Plans:")
                for key, value in plans[plan_type].items():
                    print(f"{key}. {value['size']} - ₦{value['price']} ({value['valid']})")

                try:
                    choice = int(input("Select a plan: "))
                except ValueError:
                    print("Invalid input. Please enter a valid number.\n")
                    continue

                if choice in plans[plan_type]:
                    selected_plan = plans[plan_type][choice]
                    print(f"\nYou selected {selected_plan['size']} for ₦{selected_plan['price']}")

                    sql = "INSERT INTO purchases (customer_id, size, price, validity) VALUES (%s, %s, %s, %s)"
                    val = (customer_id, selected_plan['size'], selected_plan['price'], selected_plan['valid'])
                    mycursor.execute(sql, val)
                    myconn.commit()

                    print("Purchase successful!\n")
                else:
                    print("Invalid plan choice.\n")
            elif plan_type == '4':
                break
            else:
                print("Invalid option, try again.\n")
    finally:
        mycursor.close()
        myconn.close()
