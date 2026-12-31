
# Step 1: Import
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Step 2: FastAPI app
app = FastAPI()


# Step 3: BookCreate model
class BookCreate(BaseModel):
    id: int
    title: str
    author: str
    available: bool


# Step 4: Three books ki list
books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John",
        "available": True
    },
    {
        "id": 2,
        "title": "FastAPI Guide",
        "author": "David",
        "available": False
    },
    {
        "id": 3,
        "title": "JavaScript",
        "author": "Alex",
        "available": True
    }
]


# Step 5: GET all books with optional filter
@app.get("/books")
def get_books(available: bool = None):

    if available is None:
        return books

    result = []

    for book in books:
        if book["available"] == available:
            result.append(book)

    return result


# Step 6: GET books statistics
@app.get("/books/stats")
def get_stats():

    total = len(books)

    available_count = 0

    for book in books:
        if book["available"]:
            available_count += 1

    return {
        "total": total,
        "available": available_count
    }


# Step 7: GET book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):

    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# Step 8: POST new book
@app.post("/books")
def create_book(book: BookCreate):

    for existing_book in books:
        if existing_book["title"].lower() == book.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Book already exists"
            )

    new_book = book.model_dump()

    books.append(new_book)

    return new_book
