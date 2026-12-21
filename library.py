from collections import deque

library = {
    "101": ["Python", "Amit", True],
    "102": ["Java", "Rahul", True]
}

borrow_queue = deque()

def add_book():
    bid = input("Enter ID: ")
    if bid in library:
        print("ID already exists!")
    else:
        name = input("Enter Name: ")
        author = input("Enter Author: ")
        library[bid] = [name, author, True]
        print("Book added!")

def show_books():
    for bid, book in library.items():
        print(bid, book)

def search_book():
    bid = input("Enter ID: ")
    if bid in library:
        print("Book Found:", library[bid])
    else:
        print("Book not found!")

def borrow_book():
    bid = input("Enter ID: ")
    if bid in library and library[bid][2]:
        borrow_queue.append(bid)
        print("Request added!")
    else:
        print("Book unavailable!")

def process_borrow():
    if borrow_queue:
        bid = borrow_queue.popleft()
        if library[bid][2]:
            library[bid][2] = False
            print("Borrowed:", library[bid][0])
        else:
            print("Already borrowed!")
    else:
        print("No requests!")

while True:
    print("\n1.Add Book")
    print("2.Show Books")
    print("3.Search Book")
    print("4.Borrow Book")
    print("5.Process Borrowing")
    print("0.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        show_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        process_borrow()
    elif choice == "0":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")