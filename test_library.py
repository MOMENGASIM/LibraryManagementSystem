import pytest
from library import Book, LibraryReport, Member, Library, PremiumMember


def test_book_valid_data():
    result = Book("Clean Code", "Robert Martin", 101)

    assert result.title == "Clean Code"
    assert result.author == "Robert Martin"
    assert result.isbn == 101
    assert result.is_available is True


def test_member_valid_data():
    result = Member("Momen", 101)

    assert result.name == "Momen"
    assert result.member_id == 101
    assert result.borrowed_books == []


def test_member_empty_name():
    with pytest.raises(ValueError, match="Name must be a string and cannot be empt"):
        Member("  ", 102)


@pytest.mark.parametrize("member_id", [0, -5, "101", 2.5, True])
def test_member_id(member_id):
    with pytest.raises(ValueError, match="Member ID must be a positive integer"):
        Member("Momen", member_id)   


def test_book_empty_title():
    with pytest.raises(ValueError, match="The title must be a string and cannot be empty"):
        Book(" ", "Robert", 120)


def test_book_empty_author():
    with pytest.raises(ValueError, match="The author must be string and not empty"):
        Book("The theory", " ", 130)  

def test_nonstring_title_book():   
    with pytest.raises (ValueError, match= "The title must be a string and cannot be empty") : 
        Book(123, "Momen",10)  

def test_nonstring_author_book():
    with pytest.raises (ValueError, match= "The author must be string and not empty") : 
        Book("Clean Code", 123, 10)

def test_book_invalid_is_availble():
    with pytest.raises (ValueError, match = "the value must be a boolean"):
        Book("Clean Code", "Robert Martin", 102, "availabe")

def test_member_nonstring_name():
    with pytest.raises(ValueError, match="Name must be a string and cannot be empty"):
        Member(123, 101)  


@pytest.mark.parametrize("isbn", [0,"11", -20, "True",True])
def test_nonvalid_isbn_book(isbn):
    with pytest.raises(ValueError, match="ISBN must be a positive integer"):
        Book("Clean Code", "Robert Martin", isbn)

        



def test_borrow_book():
    book = Book("Clean Code", "Robert Martin", 101)
    member = Member("Momen", 120)

    member.borrow_book(book)

    assert book.is_available is False
    assert book in member.borrowed_books


def test_return_book():
    book = Book("MK", "RM", 12)
    member = Member("Hila", 10)

    member.borrow_book(book)
    member.return_book(book)

    assert book.is_available is True
    assert book not in member.borrowed_books  

def test_prevent_two_members_borrowing_same_book():
    book = Book("Clean Code", "Robert Martin", 102)

    member1 = Member("Ali", 110)
    member2 = Member("Momen", 130)

    member1.borrow_book(book)
    member2.borrow_book(book)

    assert book in member1.borrowed_books
    assert book not in member2.borrowed_books
    assert book.is_available is False   


def test_return_book_not_borrowed():
    book = Book("Clean Code", "Robert Martin", 22)
    member = Member("Momen", 10)

    member.return_book(book)

    assert book.is_available is True
    assert book not in member.borrowed_books   

def test_add_book():
    lib = Library("Karary Library")
    book = Book("TEDx", "HO", 12)

    lib.add_book(book)

    assert book in lib.books
    assert len(lib.books) == 1 


def test_prevent_duplicate_book():
    book1 = Book("TEDx", "Xx", 22)
    book2 = Book("Books", "Zz", 22)

    lib = Library("Omdurman Library")

    lib.add_book(book1)
    lib.add_book(book2)

    assert len(lib.books) == 1
    assert book1 in lib.books
    assert book2 not in lib.books


def test_register_member():
    lib = Library("Karary Library")
    member = Member("Hani", 100)

    lib.register_member(member)

    assert member in lib.members
    assert len(lib.members) == 1


def test_prevent_duplicate_member():
    member1 = Member("Mohammed", 12)
    member2 = Member("Momen", 12)

    lib = Library("Karary Library")

    lib.register_member(member1)
    lib.register_member(member2)

    assert len(lib.members) == 1
    assert member1 in lib.members
    assert member2 not in lib.members    


def test_library_borrow_book():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 100)
    member = Member("Momen", 12)

    lib.add_book(book)
    lib.register_member(member)

    lib.borrow_book(12, 100)

    assert book.is_available is False
    assert book in member.borrowed_books  

def test_library_return_book():
    lib = Library("Karary Library")
    book = Book("Free Games", "Hi", 25)
    member = Member("Roni", 50)

    lib.add_book(book)
    lib.register_member(member)

    lib.borrow_book(50, 25)
    lib.return_book(50, 25)

    assert book.is_available is True
    assert book not in member.borrowed_books  

def test_borrow_nonexistent_book():
    lib = Library("Karary Library")
    member = Member("Megdad", 30)

    lib.register_member(member)
    lib.borrow_book(30, 2)

    assert member.borrowed_books == []


def test_borrow_by_unregistered_member():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 1)

    lib.add_book(book)
    lib.borrow_book(20, 1)

    assert book.is_available is True   

def test_library_return_unborrowed_book():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 1)
    member = Member("Monzer", 101)

    lib.add_book(book)
    lib.register_member(member)

    lib.return_book(101, 1)

    assert book.is_available is True
    assert book not in member.borrowed_books  


def test_search_book():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 1)

    lib.add_book(book)
    books = lib.search_books("clean")

    assert book  in books      

def test_search_nonexistent_book():
    lib = Library("Karary Library")
    book = Book("Python Programming", "Me", 3)

    lib.add_book(book)
    books = lib.search_books("Java")

    assert  books == []

def test_remove_book():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 2)

    lib.add_book(book)
    lib.remove_book(2)

    assert book not in lib.books  

def test_remove_borrowed_book():
    lib = Library("Karary Library")
    book = Book("G", "H", 1)
    member = Member("M", 10)

    lib.add_book(book)
    lib.register_member(member)
    lib.borrow_book(10, 1)

    lib.remove_book(1)

    assert book in lib.books

def test_remove_member():
    lib = Library("Karary Library")
    member = Member("Momen", 1)

    lib.register_member(member)
    lib.remove_member(1)

    assert member not in lib.members 

def test_remove_member_with_borrowed_books():
    lib = Library("Karary Library")
    member = Member("Momen", 11)
    book = Book("Start", "X", 1)

    lib.add_book(book)
    lib.register_member(member)
    lib.borrow_book(11, 1)

    lib.remove_member(11)

    assert member in lib.members        

def test_find_book():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 1)

    lib.add_book(book)

    result = lib.find_book(1)

    assert result is book


def test_find_nonexistent_book():
    lib = Library("Karary Library")

    result = lib.find_book(3)

    assert result is None


def test_find_member():
    lib = Library("Karary Library")
    member = Member("Momen", 1)

    lib.register_member(member)

    result = lib.find_member(1)

    assert result is member


def test_find_nonexistent_member():
    lib = Library("Karary Library")

    result = lib.find_member(5)

    assert result is None       

def test_display_member_books(capsys):

    lib = Library("Karary Library")
    libr = LibraryReport(lib)
    member = Member("Megdad", 12)
    book = Book("Clean Code", "Robert Martin", 1)

    lib.add_book(book)
    lib.register_member(member)
    lib.borrow_book(12, 1)

    libr.display_member_books(12)

    captured = capsys.readouterr()

    assert "Clean Code" in captured.out
    assert "1" in captured.out

def test_display_member_books_empty(capsys):
    lib = Library("Karary Library")
    libr = LibraryReport(lib)
    member = Member("Megdad", 2)

    lib.register_member(member)
    capsys.readouterr()

    libr.display_member_books(2)

    captured = capsys.readouterr()

    assert captured.out == "No borrowed books\n"  


def test_display_books(capsys):
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 101)
    libr = LibraryReport(lib)

    lib.add_book(book)
    capsys.readouterr()

    libr.display_books()

    captured = capsys.readouterr()

    assert "Clean Code" in captured.out
    assert "Robert Martin" in captured.out
    assert "101" in captured.out

def test_display_members(capsys):
    lib = Library("Karary Library")
    member = Member("Momen", 101)
    libr = LibraryReport(lib)

    lib.register_member(member)
    capsys.readouterr()

    libr.display_members()

    captured = capsys.readouterr()

    assert "Momen" in captured.out
    assert "101" in captured.out
    assert "Borrowed books: 0" in captured.out   

def test_return_book_nonexistent_member():
    lib = Library("Karary")
    book = Book("Clean Code", "Robert Martin", 1)

    lib.add_book(book)

    result = lib.return_book(5, 1)

    assert result is False

def test_return_nonexistent_book():
    lib = Library("Karary")
    member = Member("Momen", 1)

    lib.register_member(member)

    result = lib.return_book(1, 5)

    assert result is False    

def test_remove_nonexistent_book():
    lib = Library("Karary Library")

    result =lib.remove_book(100)
    assert result is False 



def test_remove_nonexistent_member():
    lib = Library("Karary Library")

    result = lib.remove_member(100)
    assert result is False 


def test_display_books_for_nonexistent_member(capsys):
    lib = Library("Karary Library")
    libr = LibraryReport(lib)

    libr.display_member_books(100)

    captured = capsys.readouterr()
    assert "Member not found" in captured.out             

def test_book_invalid_isbn():
    with pytest.raises(ValueError):
        Book("Clean Code", "Robert Martin", 0)

def test_return_available_book():
    book = Book("Clean Code", "Robert Martin", 101)

    result = book.return_book()

    assert result is False
    assert book.is_available is True    
 
@pytest.mark.parametrize("keyword", [None, 123, " "])
def test_search_books_invalid_keyword(keyword):
    lib = Library("Karary Library")
    with pytest.raises(ValueError, match="Keyword must be a string and cannot be empty"):
        lib.search_books(keyword) 

def test_add_premium_member ():
    lib = Library ("Karary Library")
    member = PremiumMember("Momen", 101)
    lib.register_member(member)
    assert member in lib.members
    assert member.name == "Momen"
    assert member.member_id == 101

def test_return_book_failing(monkeypatch):
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 101)
    member = Member("Momen", 12)

    lib.add_book(book)
    lib.register_member(member)
    lib.borrow_book(12, 101)

    monkeypatch.setattr(book, "return_book", lambda: False)

    result = lib.return_book(12, 101)

    assert result is False

def test_borrow_book_failing():
    lib = Library("Karary Library")
    book = Book("Clean Code", "Robert Martin", 101)
    member = PremiumMember("Momen", 12)

    lib.register_member(member)
    for i in range(10):
        lib.add_book(Book(f"Book {i}", "Author", i + 1))
        lib.borrow_book(12, i + 1)
    
    assert len(member.borrowed_books) == 10 

    result = member.borrow_book(book)
    assert result is False
    assert len(member.borrowed_books) == 10 

@pytest.mark.parametrize("lib_name", [10 ," "])
def test_nonvalid_library_name(lib_name):
    with pytest.raises (ValueError , match = "Library name must be a string and cannot be empty"):
        Library(lib_name)

def test_add_nonvalid_book():
    lib = Library("Karary University")
    with pytest.raises (TypeError, match = "The book must be an instance of the Book class"):
        lib.add_book(120)  

def test_register_nonvalid_member():
    lib = Library("Karary Library")
    with pytest.raises (TypeError, match = "The member must be an instance of the Member class"):
        lib.register_member(50)


def test_find_book_nonvalid_datatype():
    lib = Library("Omdurman")
    with pytest.raises (TypeError, match = "ISBN must be an integer"): 
        lib.find_book("ABC")


@pytest.mark.parametrize("isbn", [-5,0])
def test_find_book_nonvalid_data(isbn):
    lib = Library("Omdurman Library")
    with pytest.raises(ValueError, match ="ISBN must be a positive integer"):
        lib.find_book(isbn)

def test_find_member_nonvalid_datatype():
    lib = Library("Omdurman")
    with pytest.raises (TypeError, match = "Member ID must be an integer"):
        lib.find_member("Abc") 


@pytest.mark.parametrize("member_id", [-5,0])
def test_find_member_nonvalid_data(member_id):
    lib = Library("Omdurman")             
    with pytest.raises(ValueError, match ="Member ID must be a positive integer"):
        lib.find_member(member_id)

def test_create_LibraryReport_nonvalid_data():
    lib = "Omdurman" 
    with pytest.raises (TypeError, match = "The library must be an instance of the Library class"):
        LibraryReport(lib)       