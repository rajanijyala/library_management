from models.book import Book
from models.member import StudentMember, FacultyMember
from services.library_service import (
    add_book,
    show_books,
    search_book,
    borrow_book,
    return_book,
    add_member
)


def menu():

    while True:

        print("\n")
        print("=" * 40)
        print(" LIBRARY MANAGEMENT SYSTEM ")
        print("=" * 40)
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Add Member")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ")

        if choice == "1":

            book_id = int(input("Enter Book ID: "))
            title = input("Enter Title: ")
            author = input("Enter Author: ")

            book = Book(
                book_id,
                title,
                author
            )

            add_book(book)

        elif choice == "2":

            show_books()

        elif choice == "3":

            title = input("Enter Book Title: ")
            search_book(title)

        elif choice == "4":

            book_id = int(
                input("Enter Book ID to Borrow: ")
            )

            borrow_book(book_id)

        elif choice == "5":

            book_id = int(
                input("Enter Book ID to Return: ")
            )

            return_book(book_id)

        elif choice == "6":

            member_id = int(input("Enter Member ID: "))
            name = input("Enter Member Name: ")
            member_type = input("Enter Member Type (Student/Faculty): ").strip().title()

            if member_type == "Student":
                member = StudentMember(member_id, name)
            elif member_type == "Faculty":
                member = FacultyMember(member_id, name)
            else:
                print("Invalid Member Type")
                continue

            add_member(member)

        elif choice == "7":

            print("Thank You!")
            break

        else:

            print("Invalid Choice")


if __name__ == "__main__":
    menu()