from datetime import datetime
import random
from database import mycon

def register():
    myconn = mycon()
    mycursor = myconn.cursor()

    print("=======CREATE NEW ACCOUNT=======")
    first_name = input("ENTER YOUR FIRST NAME: ")
    last_name = input("ENTER YOUR LAST NAME: ")
    phone_number = input("ENTER YOUR PHONE NUMBER: ")
    if not phone_number.isdigit():
        print("❌ Phone number must be numeric.")
        return

    gender = input("FEMALE/MALE: ").strip().upper()
    if gender not in ["FEMALE", "MALE"]:
        print("❌ Gender must be FEMALE or MALE.")
        return

    dob_input = input("YOUR DATE OF BIRTH (DD/MM/YYYY): ")
    try:
        dob = datetime.strptime(dob_input, "%d/%m/%Y")
        date_of_birth = dob.strftime("%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format. Use DD/MM/YYYY.")
        return

    try:
        age = int(input("Enter your current age: "))
    except ValueError:
        print("❌ Age must be a number.")
        return

    if age < 16:
        print("❌ You must be at least 16 years old to register.")
        return

    email = input("YOUR EMAIL: ")
    pin = input("CREATE 4 DIGIT PIN: ")
    if len(pin) != 4 or not pin.isdigit():
        print("❌ PIN must be exactly 4 digits.")
        return

    password = input("CREATE PASSWORD: ")

    # Generate a unique random account number
    while True:
        account_number = str(random.randint(100000000, 999999999))
        mycursor.execute("SELECT 1 FROM customers WHERE account_number = %s", (account_number,))
        if not mycursor.fetchone():
            break

    # SQL query to insert data into the customer table
    sql = """INSERT INTO customers
             (first_name, last_name, date_of_birth, gender, age, email, phone_number, account_number, pin, password)
             VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

    values = (
        first_name, last_name, date_of_birth, gender, age,
        email, phone_number, account_number, pin, password
    )

    try:
        mycursor.execute(sql, values)
        customer_id = mycursor.lastrowid

        mycursor.execute(
            "INSERT INTO accounts (account_number, customer_id, balance) VALUES (%s, %s, %s)",
            (account_number, customer_id, 0.0)
        )

        myconn.commit()
        print("\n✅ ACCOUNT CREATED SUCCESSFULLY")
        print("YOUR ACCOUNT NUMBER IS:", account_number)
    except Exception as e:
        print(f"❌ Error: {e}")
        myconn.rollback()
    finally:
        mycursor.close()
        myconn.close()