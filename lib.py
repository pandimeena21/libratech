from abc import ABC, abstractmethod

# ---------- Abstraction ----------
class Person(ABC):
    def _init_(self, id, name):
        self.__id = id
        self.__name = name

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    @abstractmethod
    def display(self):
        pass


# ---------- Inheritance ----------
class Member(Person):
    def _init_(self, id, name, phone):
        super()._init_(id, name)
        self.phone = phone

    # ---------- Polymorphism ----------
    def display(self):
        print("Member ID :", self.get_id())
        print("Member Name :", self.get_name())
        print("Phone :", self.phone)


class Staff(Person):
    def _init_(self, id, name):
        super()._init_(id, name)

    # ---------- Polymorphism ----------
    def display(self):
        print("Staff ID :", self.get_id())
        print("Staff Name :", self.get_name())


# ---------- Encapsulation ----------
class Book:
    def _init_(self, book_id, title, author):
        self.__book_id = book_id
        self.__title = title
        self.__author = author

    def display(self):
        print("Book ID :", self.__book_id)
        print("Book Name :", self.__title)
        print("Author :", self.__author)

    def get_book_id(self):
        return self.__book_id


# ---------- Main Library Class ----------
class Library:
    def _init_(self):
        self.books = []
        self.members = []
        self.staffs = []

    def add_book(self):
        bid = input("Book ID : ")
        name = input("Book Name : ")
        author = input("Author : ")

        book = Book(bid, name, author)  # Object
        self.books.append(book)
        print("Book Added Successfully!")

    def view_books(self):
        if len(self.books) == 0:
            print("No Books Available.")
        else:
            for book in self.books:
                book.display()

    def add_member(self):
        mid = input("Member ID : ")
        name = input("Member Name : ")
        phone = input("Phone Number : ")

        member = Member(mid, name, phone)
        self.members.append(member)
        print("Member Added Successfully!")

    def view_members(self):
        if len(self.members) == 0:
            print("No Members Available.")
        else:
            for member in self.members:
                member.display()

    def add_staff(self):
        sid = input("Staff ID : ")
        name = input("Staff Name : ")

        staff = Staff(sid, name)
        self.staffs.append(staff)
        print("Staff Added Successfully!")

    def view_staff(self):
        if len(self.staffs) == 0:
            print("No Staff Available.")
        else:
            for staff in self.staffs:
                staff.display()


# ---------- Object Creation ----------
library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Add Member")
    print("4. View Members")
    print("5. Add Staff")
    print("6. View Staff")
    print("7. Exit")

    choice = int(input("Enter Choice : "))

    if choice == 1:
        library.add_book()

    elif choice == 2:
        library.view_books()

    elif choice == 3:
        library.add_member()

    elif choice == 4:
        library.view_members()

    elif choice == 5:
        library.add_staff()

    elif choice == 6:
        library.view_staff()

    elif choice == 7:
        print("Exiting Library Management System...")
        break

    else:
        print("Invalid Choice!")