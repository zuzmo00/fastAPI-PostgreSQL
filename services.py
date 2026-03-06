from models import Book
from sqlalchemy.orm import session
from schemas import BookCreate

def createBook(db:session,data:BookCreate):
    book=Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book
def getBooks(db):
    return db.query(Book).all()

def getBookById(db:session,bookId:int):
    return db.query(Book).filter(Book.id==bookId).first()

def updateBook(db:session,bookNew:BookCreate,id:int):
    book_old=db.query(Book).filter(Book.id==id).first()
    if book_old:
        for k,v in bookNew.model_dump().items():
            setattr(book_old,k,v)
        db.commit()
        db.refresh(book_old)
    return book_old