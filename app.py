import mysql.connector
import os

db = mysql.connector.connect(
    host=os.getenv("DB_HOST", "mysql-service"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", "example"),
    database=os.getenv("DB_NAME", "mydatabase")
)

cursor = db.cursor()


def menu():
    while True:
        print("\nMenu:")
        print("1. Show all tables")
        print("2. Run custom query")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            cursor.execute("SHOW TABLES")
            for table in cursor.fetchall():
                print(table)
        elif choice == "2":
            query = input("Enter SQL query: ")
            cursor.execute(query)
            try:
                results = cursor.fetchall()
                for row in results:
                    print(row)
            except:
                print("Query executed (no results to fetch).")
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
