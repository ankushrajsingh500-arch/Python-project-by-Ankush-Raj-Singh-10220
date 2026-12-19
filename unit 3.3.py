class Book:
    def init(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:
    def init(self, name):
        self.name = name
        self.books = []
        self.fine = 0


class Library:
    loan_days = 14

    def init(self):
        self.catalog = []
        self.history = []

    def add_book(self, book):
        self.catalog.append(book)

    def issue_book(self, title, member):
        for book in self.catalog:
            if book.title.lower() == title.lower() and book.available:
                book.available = False
                member.books.append(book)
                self.history.append("Issued: " + title)
                print("Book issued successfully")
                return
        print("Book not available")

    def return_book(self, title, member, days):
        for book in member.books:
            if book.title.lower() == title.lower():
                book.available = True
                member.books.remove(book)
                fine = max(0, days - Library.loan_days) * 5
                member.fine += fine
                self.history.append("Returned: " + title)
                print("Book returned. Fine:", fine)
                return
        print("Book not found")

    def search(self, name):
        found = False
        for book in self.catalog:
            if name.lower() in book.title.lower() or name.lower() in book.author.lower():
                print(book.title, "-", book.author)
                found = True
        if not found:
            print("Book not found")

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days


library = Library()

library.add_book(Book("1234567890123", "Python", "Guido"))
library.add_book(Book("1234567890124", "Java", "James"))

member = Member("Rahul")

while True:
    print("\n1. Search Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show History")
    print("5. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 1:
            name = input("Enter title or author: ")
            library.search(name)

        elif ch == 2:
            title = input("Enter book title: ")
            library.issue_book(title, member)

        elif ch == 3:
            title = input("Enter book title: ")
            days = int(input("Enter days kept: "))
            library.return_book(title, member, days)

        elif ch == 4:
            print("History:", library.history)
            print("Member Fine:", member.fine)

        elif ch == 5:
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter valid input")