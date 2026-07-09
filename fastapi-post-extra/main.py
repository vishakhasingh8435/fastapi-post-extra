from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "The Guide",
        "author": "R K Narayan",
        "genre": "Fiction",
        "language": "English",
    },
    {
        "id": 2,
        "title": "Wings of Fire",
        "author": "A P J Abdul Kalam",
        "genre": "Biography",
        "language": "English",
    },
]


class BookCreate(BaseModel):
    title: str
    author: str
    genre: str
    language: str


class BookUpdate(BaseModel):
    title: str
    author: str
    genre: str
    language: str


@app.get("/books")
def get_books():
    return books


@app.get("/books/{book_id}")
def get_book_by_id(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book Not found")


@app.post("/books", status_code=201)
def create_book(book: BookCreate):
    new_id = max((book["id"] for book in books), default=0) + 1
    new_book = {
        "id": new_id,
        "author": book.author,
        "language": book.language,
        "genre": book.genre,
        "title": book.title,
    }
    books.append(new_book)
    return {"message": "Book Added Sucessfully", "book": new_book}


@app.put("/books/{book_id}")
def update_book(book_id: int, book: BookUpdate):
    for existing_book in books:
        if existing_book["id"] == book_id:
            existing_book.update(book.model_dump())
            return {"message": "Book updated succesfully", "book": existing_book}
    raise HTTPException(status_code=404, detail="Book not found")


class bookpatch(BaseModel):
    title: Optional[str] = None
    genre: Optional[str] = None
    language: Optional[str] = None
    author: Optional[str] = None


@app.patch("/books/{book_id}")
def book_patch(book_id: int, book: bookpatch):
    for existing_book in books:
        if book.author is not None:
            existing_book["author"] = book.author
        if book.author is not None:
            existing_book["title"] = book.title
        if book.author is not None:
            existing_book["genre"] = book.genre
        if book.author is not None:
            existing_book["language"] = book.language
        return {"message": "book updated successfully", "book": existing_book}
    raise HTTPException(status_code=404, detail="book not found")


@app.delete("/books/{book_id}")
def delete(book_id: int):
    for existing_book in books:
        if existing_book["id"] == book_id:
            books.remove(existing_book)
            return {"message": "Book deleted successfully", "book": existing_book}
    raise HTTPException(status_code=404, detail="Book not found")


