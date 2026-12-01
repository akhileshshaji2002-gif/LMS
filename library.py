
import mysql.connector

# Connect to MySQL database
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="akhilesh",
    database="library_db"
)

cur = con.cursor()


# Add Book
def add_book():
    book_id = int(input("Enter Book ID: "))
    book_name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    category = input("Enter Category: ")
    quantity = int(input("Enter Quantity: "))

    try:
        sql = "INSERT INTO books VALUES (%s, %s, %s, %s, %s)"
        values = (book_id, book_name, author, category, quantity)

        cur.execute(sql, values)
        con.commit()

        print("Book added successfully!")

    except mysql.connector.IntegrityError:
        print("Book ID already exists!")

    except mysql.connector.Error as e:
        print("Database error:", e)


# View All Books
def view_books():
    cur.execute("SELECT * FROM books")
    result = cur.fetchall()

    if result:
        print("\n--- Book Details ---")
        for book in result:
            print("Book ID:", book[0])
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Category:", book[3])
            print("Quantity:", book[4])
            print("-------------------")
    else:
        print("No books available.")


# Search Book using Book ID
def search_book():
    book_id = int(input("Enter Book ID to search: "))

    cur.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
    book = cur.fetchone()

    if book:
        print("\nBook Found!")
        print("Book ID:", book[0])
        print("Book Name:", book[1])
        print("Author:", book[2])
        print("Category:", book[3])
        print("Quantity:", book[4])
    else:
        print("Book not found.")


# Delete Book using Book ID
def delete_book():
    book_id = int(input("Enter Book ID to delete: "))

    cur.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
    book = cur.fetchone()

    if book:
        cur.execute("DELETE FROM books WHERE book_id = %s", (book_id,))
        con.commit()
        print("Book deleted successfully!")
    else:
        print("Book ID not found.")


# Main Menu
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        delete_book()

    elif choice == "5":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")

cur.close()
con.close()
