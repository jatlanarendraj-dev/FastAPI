from typing import Optional

from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field

from starlette import status

app = FastAPI()

class Book():
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: str

    def __init__(self, id, title, author, description, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.publised_date = published_date

class BookReq(BaseModel):
    id : Optional[int] = None  #with this optional we don't need to send id in the request
    title : str = Field(min_length=3)
    author : str = Field(min_length=3)
    description : str = Field(min_length=3)
    rating : int = Field(ge=0, lt=6)
    published_date : str

    model_config = {
        "json_schema_extra":{
            "example": {
                "title": "A new Book",
                "author": "Narendra",
                "description": "A Beautiful Book",
                "rating": 5,
                "published_date": "20-01-2021"
            }
        }
    }

Books = [
    Book(1, "Amma Diary lo Konni Pagilu", "Ravi Mantri", "A Beautiful Love Story", 10, "20-10-2020"),
    Book(2, "Througout the Years", "Krishna", "A Beautiful Love Story Of a young Boy", 8, "10-09-2024"),
]

@app.get("/books", status_code=status.HTTP_200_OK)
async def getBooks():
    return Books

@app.post("/add-book", status_code=status.HTTP_201_CREATED)
async def addBook(req: BookReq):
    bookType = Book(**req.model_dump())
    print(type(bookType))
    Books.append(find_book_id(bookType))

def find_book_id(book: Book):
    book.id = 1 if len(Books) == 0 else Books[-1].id + 1
    return book

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def fetch_by_id(book_id: int = Path(gt=0)):
    book_found = False
    for book in Books:
        if book.id == book_id:
            book_found = True
            return book
        if not book_found:
            raise HTTPException(status_code=404, detail="Item Not Found")

@app.get("/book/", status_code=status.HTTP_200_OK)
async def fetch_by_rating(rating: int = Query(gt=0, le=10)):
    result_arr = []
    for book in Books:
        if book.rating == rating:
            result_arr.append(book)
    return result_arr

@app.put("/book/update_book", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(bookReq: BookReq):
    book_found = False
    for i in range(len(Books)):
        if Books[i].id == bookReq.id:
            book_found = True
            Books[i] = bookReq
        if not book_found:
            raise HTTPException(status_code=404, detail="Item Not Found")

@app.delete("/book/delete/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    for i in range(len(Books)):
        if Books[i].id == book_id:
            Books.pop(i)
            break