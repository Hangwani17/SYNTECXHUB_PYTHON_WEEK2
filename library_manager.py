import json
import os

DATA_FILE = "library.json"


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.issued = False

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


class Library:
    def __init__(self):
        self.books = []
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                self.books = json.load(file)

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.books, file, indent=4)

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author: ")
        book = Book(title, author)
        self.books.append(book.to_dict())
        self.save_data()
        print("Book added successfully!")

    def list_books(self):
        for b in self.books:
            status = "Issued" if b["issued"] else "Available"
            print(f"{b['title']} by {b['author']} - {status}")

    def issue_book(self):
        title = input("Enter book title to issue: ")
        for b in self.books:
            if b["title"].lower() == title.lower():
                if b["issued"]:
                    print("Book already issued.")
                else:
                    b["issued"] = True
                    self.save_data()
                    print("Book issued successfully.")
                return
        print("Book not found.")

    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books if b["issued"])
        print(f"Total books: {total}")
        print(f"Issued books: {issued}")


def main():
    library = Library()

    while True:
        print("\n1. Add Book\n2. List Books\n3. Issue Book\n4. Report\n5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.list_books()
        elif choice == "3":
            library.issue_book()
        elif choice == "4":
            library.report()
        elif choice == "5":
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()
