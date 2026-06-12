from databse.db import books_collection, members_collection


def _ensure_db_available():
    if books_collection is None:
        print("Database is not available. Please start MongoDB and try again.")
        return False
    return True


def add_book(book):

    if not _ensure_db_available():
        return

    existing = books_collection.find_one(
        {"book_id": book.book_id}
    )

    if existing:
        print("Book ID already exists!")
        return

    books_collection.insert_one(book.to_dict())
    print("Book Added Successfully")


def show_books():

    if not _ensure_db_available():
        return

    books = books_collection.find()

    print("\nLibrary Books")
    print("-" * 70)

    for book in books:
        status = "Available" if book["available"] else "Borrowed"

        print(
            f'ID: {book["book_id"]} | '
            f'Title: {book["title"]} | '
            f'Author: {book["author"]} | '
            f'Status: {status}'
        )


def search_book(title):

    if not _ensure_db_available():
        return

    book = books_collection.find_one(
        {"title": {"$regex": title, "$options": "i"}}
    )

    if book:
        status = "Available" if book["available"] else "Borrowed"

        print("\nBook Found")
        print("-" * 50)
        print(f"ID: {book['book_id']}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Status: {status}")
    else:
        print("Book Not Found")


def borrow_book(book_id):

    if not _ensure_db_available():
        return

    result = books_collection.update_one(
        {
            "book_id": book_id,
            "available": True
        },
        {
            "$set": {"available": False}
        }
    )

    if result.modified_count:
        print("Book Borrowed Successfully")
    else:
        print("Book Not Available")


def return_book(book_id):

    if not _ensure_db_available():
        return

    result = books_collection.update_one(
        {"book_id": book_id},
        {
            "$set": {"available": True}
        }
    )

    if result.modified_count:
        print("Book Returned Successfully")
    else:
        print("Book Not Found")


def add_member(member):

    if members_collection is None:
        print("Database is not available. Please start MongoDB and try again.")
        return

    existing = members_collection.find_one(
        {"member_id": member.member_id}
    )

    if existing:
        print("Member ID already exists!")
        return

    members_collection.insert_one(member.to_dict())
    print("Member Added Successfully")