MAX_BOOKS = 100

books = []
count = 0

def add_book():
    global count
    if count >= MAX_BOOKS:
        print("Library is full!")
        return

    try:
        book_id = int(input("Enter book id: "))
    except ValueError:
        print("Invalid ID!")
        return

    title = input("Enter book title: ")
    author = input("Enter author name: ")

    books.append({
        "id": book_id,
        "title": title,
        "author": author
    })

    count += 1
    print("Book added successfully")


def view_books():
    if count == 0:
        print("No books available")
        return

    print("\nList of books:")
    for book in books:
        print(f"ID: {book['id']}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print("-------------------")


def search_book():
    try:
        book_id = int(input("Enter book id to search: "))
    except ValueError:
        print("Invalid ID!")
        return

    for book in books:
        if book["id"] == book_id:
            print("Book found:")
            print(f"ID: {book['id']}")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            return

    print("Book not found")


def delete_book():
    global count
    try:
        book_id = int(input("Enter book id to delete: "))
    except ValueError:
        print("Invalid ID!")
        return

    for i, book in enumerate(books):
        if book["id"] == book_id:
            books.pop(i)
            count -= 1
            print("Book deleted successfully")
            return

    print(f"Book with id {book_id} not found")


def update_book():
    try:
        book_id = int(input("Enter book id to update: "))
    except ValueError:
        print("Invalid ID!")
        return

    for book in books:
        if book["id"] == book_id:
            book["title"] = input("Enter new title: ")
            book["author"] = input("Enter new author: ")
            print("Book updated successfully")
            return

    print(f"Book with id {book_id} not found")


# Main Menu
while True:
    print("\n=== Simple Library Management ===")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input!")
        continue

    if choice == 1:
        add_book()
    elif choice == 2:
        view_books()
    elif choice == 3:
        search_book()
    elif choice == 4:
        delete_book()
    elif choice == 5:
        update_book()
    elif choice == 6:
        print("Exiting program")
        break
    else:
        print("Invalid choice!")