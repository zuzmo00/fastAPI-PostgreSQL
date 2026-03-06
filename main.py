from fastapi import FastAPI,Depends,HTTPException
import services,models,schemas
from db import  getDb,engine
from sqlalchemy.orm import Session

app=FastAPI()

@app.get("/books/", response_model=list[schemas.Book])
def getAllBooks(db:Session=Depends(getDb)):
    return services.getBooks(db)

@app.post("/books/",response_model=schemas.Book)
def createNewBook(book:schemas.BookCreate,db:Session=Depends(getDb)):
    return services.createBook(db,book)

@app.get("/books/{id}",response_model=schemas.Book)
def getBookById(id:int,db:Session=Depends(getDb)):
    book=services.getBookById(db,id)
    if book:
        return book
    raise HTTPException(status_code=404,detail="Invalid")

@app.put("/books/{id}",response_model=schemas.Book)
def update(book:schemas.BookCreate,id:int,db:Session=Depends(getDb)):
    update=services.updateBook(db,book,id)
    if not update:
        raise HTTPException(status_code=404,detail="not found")
    return update