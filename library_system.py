"""
Library Management System
PRG1406 - Advanced Programming (Python and C)
Group Assignment 1
"""

class LibraryItem:
    _item_count = 0

    def __init__(self, title, year, price, is_available):
        self.title = title
        self.year = year
        self.price = price
        self.is_available = is_available
        LibraryItem._item_count += 1

    def __str__(self):
        status = "Available" if self.is_available else "Checked out"
        return f"[{self.__class__.__name__}] '{self.title}' ({self.year}) | CFA {self.price:,.0f} | {status}"

    def __eq__(self, other):
        if not isinstance(other, LibraryItem):
            return NotImplemented
        return self.title.lower() == other.title.lower() and self.year == other.year

    @classmethod
    def get_item_count(cls):
        return cls._item_count

    def checkout(self):
        if self.is_available:
            self.is_available = False
            return f"✓ '{self.title}' has been checked out."
        return f"✗ '{self.title}' is already checked out."

    def return_item(self):
        if not self.is_available:
            self.is_available = True
            return f"✓ '{self.title}' has been returned."
        return f"✗ '{self.title}' was not checked out."


class Book(LibraryItem):
    def __init__(self, title, year, price, is_available, author, pages, genre):
        super().__init__(title, year, price, is_available)
        self.author = author
        self.pages = pages
        self.genre = genre

    def __str__(self):
        base = super().__str__()
        return f"{base}\n   Author: {self.author} | Pages: {self.pages} | Genre: {self.genre}"

    def reading_time_hours(self, words_per_minute=250):
        total_words = self.pages * 250
        hours = total_words / (words_per_minute * 60)
        return round(hours, 2)

    @staticmethod
    def is_classic(year):
        return year < 1970


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")

def get_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("  Please enter a positive number.")

def get_bool(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("  Please type 'yes' or 'no'.")

def get_str(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  This field cannot be empty.")


def main():
    print("=" * 55)
    print("       BURKINA LIBRARY MANAGEMENT SYSTEM")
    print("=" * 55)

    books = []

    for i in range(1, 3):
        print(f"\n-- Enter details for Book {i} --")
        title = get_str("  Title          : ")
        author = get_str("  Author         : ")
        year = get_int("  Year published : ")
        pages = get_int("  Number of pages: ")
        price = get_float("  Price (CFA)    : ")
        genre = get_str("  Genre          : ")
        is_available = get_bool("  Is it available? (yes/no): ")
        book = Book(title, year, price, is_available, author, pages, genre)
        books.append(book)

    print("\n-- Member Check-out Simulation --")
    member_name = get_str("  Your name          : ")
    is_member = input("  Are you a registered member? ").strip().lower() == "yes"
    wpm = get_int("  Your reading speed (words per minute, e.g. 250): ")

    total_pages = sum(b.pages for b in books)
    average_price = sum(b.price for b in books) / len(books)
    member_discount = average_price * 0.10 if is_member else 0.0
    discounted_price = average_price - member_discount

    print("\n" + "=" * 55)
    print(f"  SUMMARY FOR: {member_name.upper()}")
    print("=" * 55)

    for idx, book in enumerate(books, 1):
        print(f"\n  Book {idx}:")
        print(f"  {book}")
        est = book.reading_time_hours(wpm)
        print(f"   Estimated read time at {wpm} wpm: {est} hours")
        classic_label = "Yes - it's a classic!" if Book.is_classic(book.year) else "No"
        print(f"   Classic (pre-1970)? {classic_label}")

    print(f"\n  Total pages across all books : {total_pages}")
    print(f"  Average price                : CFA {average_price:,.0f}")

    if is_member:
        print(f"  Member discount (10%)        : CFA {member_discount:,.0f}")
        print(f"  Price after discount         : CFA {discounted_price:,.0f}")
    else:
        print(f"  No member discount applied.")

    print(f"\n  Member status                : {'Registered' if is_member else 'Not registered'}")
    print(f"  Total items in system        : {LibraryItem.get_item_count()}")

    print(f"\n  Checking out '{books[0].title}'...")
    print(f"  {books[0].checkout()}")
    print(f"  Returning   '{books[0].title}'...")
    print(f"  {books[0].return_item()}")

    if books[0] == books[1]:
        print("\n  Both books appear to be the same title and year.")
    else:
        print(f"\n  The two books are different items.")

    print("\n" + "=" * 55)
    print("  Thank you for using the Burkina Library System!")
    print("=" * 55)

if __name__ == "__main__":
    main()
