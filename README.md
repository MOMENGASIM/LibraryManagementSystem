# Library Management System

## Description

A Library Management System built with Python, designed to manage books, members, and borrowing and returning operations.

## Features

- Borrow books
- Return books
- Add books
- Register members
- Remove books
- Remove members
- Search books
- Manage premium members
- Enforce member borrowing limits
- Prevent removal of borrowed books
- Track book availability

## Technologies Used

- **Programming Language:** Python
- **Testing Framework:** Pytest
- **Version Control:** Git
- **Code Hosting Platform:** GitHub
- **API Framework:** FastAPI
- **Database:** PostgreSQL with SQLAlchemy and Alembic


## Project Structure
```text
LibraryManagementSystem/
├── library.py
├── test_library.py
├── .gitignore
└── README.md
```
## Installation

```bash
git clone https://github.com/MOMENGASIM/LibraryManagementSystem.git

cd LibraryManagementSystem

python -m venv .venv

.venv\Scripts\Activate.ps1

pip install pytest pytest-cov
```

## Usage

```python
from library import Library, Book, Member

# Create a library
lib = Library("Karary Library")

# Create a book
book = Book("Clean Code", "Robert C. Martin", 1001)

# Create a member
member = Member("Momen", 1)

# Add book to the library
lib.add_book(book)

# Register member
lib.register_member(member)

# Borrow a book
print(lib.borrow_book(member_id=1, isbn=1001))

# Return a book
print(lib.return_book(member_id=1, isbn=1001))
```

## Testing
The core library is covered by 70 pytest tests at 99% coverage.
 ```bash
 pytest --cov=library
 ```

 ## REST API (in progress)
 A FastAPI + PostgreSQL layer is being built on the refactor/project-structure branch. Books and members CRUD endpoints are done; loans and authentication are next. See the open draft PR for progress.
 ```bash
 uvicorn app.main:app --reload
 ```
 Requires a .env file with your PostgreSQL settings (DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME).




