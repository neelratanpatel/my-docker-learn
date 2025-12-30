import time
import pymysql

def create_connection():
    for i in range(10):
        try:
            return pymysql.connect(
                host="mysqldb",
                user="root",
                password="root",
                database="userinfo"
            )
        except Exception as e:
            print("Waiting for MySQL...", e)
            time.sleep(3)
    raise Exception("Could not connect to MySQL")

# Function to creat a table to store names if it doesn't exist
def creat_table(connection):
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS names (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255))
    """)
    connection.commit()
    cursor.close()

# Funtion to insert a name into the database
def insert_name(connection, name):
    cursor = connection.cursor()
    cursor.execute("INSERT INTO names (name) VALUES (%s)", (name, ))
    connection.commit()
    cursor.close()

# Function to fetch all names from the database
def fetch_all_names(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM names")
    names = [row[0] for row in cursor.fetchall()]
    cursor.close()
    return names

# Main function
def main():
    connection = create_connection()
    creat_table(connection)

    while True:
        print("1. Add a name")
        print("2. Show all names")
        print("3. Quit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter a name: ")
            insert_name(connection, name)
            print(f"Name '{name}' added to the databse......")
        
        elif choice == "2":
            names = fetch_all_names(connection)
            if names:
                print("Names in the database: ")
                for name in names:
                    print(name)
            else:
                print("No names found in the database......")
        
        elif choice == "3":
            print("Goodbye!!!!!")
            break
        else:
            print("Invalid Choice.. Please try again............")

if __name__ == "__main__":
    main()