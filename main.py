from models import LibraryItem, Book, Magazine, DVD, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 42)
dvd = DVD("Intro to Algorithms", 3, 120)
extra = Book("Data Structures", 4, "S. Iyer")

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

print("=== 0. Abstract class check ===")
try:
    LibraryItem("x", 1)
except TypeError as e:
    print("Cannot create LibraryItem:", e)

print("\n=== 1. Borrowing with error handling ===")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book) # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

print("\n=== 2. Borrow limit and not-borrowed errors ===")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd) # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.borrow(dvd)
    alice.borrow(extra)
    print("Alice now has:", alice.borrowed_titles())
    alice.borrow(Book("One Too Many", 5, "N. Rao")) # 4th item: limit of 3
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.return_item(book) # Bob never borrowed this
except ValueError as e:
    print("Could not return:", e)

print("\n=== 3. Returning with a late fee ===")
try:
    fee = alice.return_item(book, days_late=3)
    print(f"Alice returned '{book.title}'. Late fee: Rs {fee}")
    print("Alice now has:", alice.borrowed_titles())
    print("Is the book available again?", book.is_available())
except ValueError as e:
    print("Could not return:", e)

print("\n=== 4. Polymorphism: one loop, no type checks ===")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

print("\n=== 5. Class attribute shared by all objects ===")
print("Total items created:", Book.total_items)
print("Same value via LibraryItem:", LibraryItem.total_items)

print("\n=== 6. Encapsulation ===")
try:
    print(book.__available)
except AttributeError as e:
    print("AttributeError:", e)
print("Correct way, is_available():", book.is_available())
