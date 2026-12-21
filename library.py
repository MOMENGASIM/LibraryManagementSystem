from abc import ABC, abstractmethod

class Book:
    def __init__(self, title, author, isbn, is_available=True):
        if not isinstance(title, str) or not title.strip(): 
            raise ValueError ("The title must be a string and cannot be empty")
        elif not isinstance(author , str) or not author.strip():
            raise ValueError("The author must be string and not empty")
        elif  type(isbn) is not int or isbn <= 0 :
            raise ValueError("ISBN must be a positive integer ")
        elif not isinstance(is_available, bool) :
            raise ValueError ("the value must be a boolean")
        
    

        self._title = title.strip()
        self._author = author.strip()
        self._isbn = isbn
        self._is_available = is_available


    @property
    def is_available(self):
        return self._is_available

    @property 
    def isbn(self):
        return self._isbn

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    def borrow(self):
        if self._is_available:
            self._is_available = False
            return True
        return False


    def return_book(self):
        if not self._is_available:
            self._is_available = True
            return True
        return False

class LibraryUser(ABC):
    @abstractmethod
    def borrow_book(self, book):
        pass

    @abstractmethod
    def return_book(self, book):
        pass

class Member(LibraryUser):
    def __init__(self, name, member_id):
        
        if type(member_id) is not int or member_id <= 0:
            raise ValueError("Member ID must be a positive integer")

        self.name = name
        self._member_id = member_id
        self._borrowed_books = []

    @property
    def borrowed_books(self):
        return self._borrowed_books.copy()  
    
    @property 
    def member_id(self):
        return self._member_id  

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Name must be a string and cannot be empty")
        self._name = new_name.strip()


    def borrow_book(self, book):
        if book.borrow():
            self._borrowed_books.append(book)
            return True 
        else:
            return False  


    def return_book(self, book):
        if book not in self._borrowed_books:
            return False  
        elif book.return_book():
            self._borrowed_books.remove(book)
            return True  
        else :
            return False  

class PremiumMember(Member):
    MAX_BOOKS = 10
    def __init__(self, name, member_id):
        super().__init__(name, member_id)

    def borrow_book(self, book):
        if len(self.borrowed_books) >= self.MAX_BOOKS:
            return False
        return super().borrow_book(book)


class Library:
    def __init__(self, lib_name):
        if not isinstance(lib_name, str) or not lib_name.strip():
            raise ValueError("Library name must be a string and cannot be empty")
        self.lib_name = lib_name.strip()
        self._books = []
        self._members = []

    @property
    def books(self):
        return self._books.copy()   

    @property 
    def members(self):
        return self._members.copy()

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("The book must be an instance of the Book class")

        if self.find_book(book.isbn) is not None:
            return False 
        self._books.append(book)
        return True

    def register_member(self, member):
        if not isinstance(member, Member):
            raise TypeError("The member must be an instance of the Member class")

        if self.find_member(member.member_id) is not None:
            return False
        self._members.append(member)
        return True 

    def find_book(self, isbn):
        if type(isbn) is not int:
            raise TypeError("ISBN must be an integer")
        if isbn <= 0:
            raise ValueError("ISBN must be a positive integer")
        for book in self._books:
            if book.isbn == isbn:
                return book
        return None

    def find_member(self, member_id):
        if type(member_id) is not int:
            raise TypeError("Member ID must be an integer")
        if member_id <= 0:
            raise ValueError("Member ID must be a positive integer")
        for member in self._members:
            if member.member_id == member_id:
                return member
        return None

    def borrow_book(self, member_id, isbn):
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        if member is None:
            return False
        elif book is None:
            return False
        else:
            return member.borrow_book(book)

    def return_book(self, member_id, isbn):
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        if member is None:
            return False 
        elif book is None:
            return False 
        else:
            return member.return_book(book)

    def remove_book(self, isbn):
        book = self.find_book(isbn)

        if book is None:
            return False 
        elif not book.is_available:
            return False 
        else:
            self._books.remove(book)
            return True

    def remove_member(self, member_id):
        member = self.find_member(member_id)

        if member is None:
            return False
        elif member.borrowed_books:
            return False
        else:
            self._members.remove(member)
            return True

    def search_books(self, keyword):
        if not isinstance(keyword, str) or not keyword.strip():
            raise ValueError("Keyword must be a string and cannot be empty")
        keyword = keyword.lower().strip()
        books = []

        for book in self._books:
            if keyword in book.title.lower() or keyword in book.author.lower():
                books.append(book)

        return books


class LibraryReport:
    def __init__(self, library):
        if not isinstance(library, Library):
            raise TypeError("The library must be an instance of the Library class")
        self.library = library 

    def display_books(self):
        print(f"Library: {self.library.lib_name}")
        print("Books:")
        for book in self.library.books:
            print(f"Title: {book.title}")
            print(f"Author: {book.author}")
            print(f"ISBN: {book.isbn}")
            print(f"Availability: {book.is_available}")

    def display_members(self):
        print(f"Library: {self.library.lib_name}")
        print("Members:")
        for member in self.library.members:
            print(f"Name: {member.name}")
            print(f"ID: {member.member_id}")
            print(f"Borrowed books: {len(member.borrowed_books)}")


    def  display_member_books(self, member_id):
        member = self.library.find_member(member_id)

        if member is None:
            print("Member not found")
        elif not member.borrowed_books:
            print("No borrowed books")
        else:
            print(f"Books borrowed by {member.name}:")
            for book in member.borrowed_books:
                print(f"Title: {book.title}")
                print(f"ISBN: {book.isbn}")

