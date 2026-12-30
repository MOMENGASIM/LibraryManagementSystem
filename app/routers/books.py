from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from sqlalchemy import select
from app.models import Book
from app.schemas import BookCreate, BookResponse , BookUpdate

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.post("/", response_model=BookResponse, status_code=201)
def create_book(book_data: BookCreate, db: Session = Depends(get_db)):
    new_book = Book(
    title=book_data.title,
    author=book_data.author,
    isbn=book_data.isbn
)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

@router.get("/")
def get_books(db: Session = Depends(get_db)):
    result = db.scalars(select(Book)).all()
    return [
        {
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "isbn": book.isbn,
            "is_available": book.is_available
        }
        for book in result
    ]


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


@router.put("/{book_id}" , response_model = BookResponse)
def update_book(
    book_id: int,
    book_data: BookUpdate,
    db:Session= Depends(get_db)
):
    book = db.get(Book, book_id)

    if book is None:
        raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

    book.title = book_data.title
    book.author = book_data.author
    book.isbn = book_data.isbn


    db.commit()
    db.refresh(book)
    return book


@router.delete("/{book_id}")
def delete_book(book_id: int , db:Session= Depends(get_db) ):
    book = db.get(Book,book_id)
    if book is None:
        raise HTTPException(

            status_code= 404,
            detail= "Book not found"
        )
    db.delete(book)
    db.commit()
    return {"Message": "Book deleted successfully"}
