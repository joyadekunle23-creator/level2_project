import mysql.connector

# Connect to MySQL server (without specifying database)
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Omoniyi28"
)

cursor = conn.cursor()

# Drop the database if it exists
try:
    cursor.execute("DROP DATABASE IF EXISTS bank_system")
    print("Dropped existing bank_system database.")
except mysql.connector.Error as err:
    print(f"Error dropping database: {err}")

# Now create the database and tables
with open('schema.sql', 'r') as file:
    sql_script = file.read()

# Split the script into individual statements
statements = sql_script.split(';')

for statement in statements:
    statement = statement.strip()
    if statement:
        try:
            cursor.execute(statement)
            print(f"Executed: {statement[:50]}...")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

conn.commit()
cursor.close()
conn.close()

print("Database reset and schema setup complete!")