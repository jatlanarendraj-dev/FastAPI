from fastapi import FastAPI, Body

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'subject': 'Telugu', 'author': 'Ramya'},
    {'title': 'Title Two', 'subject': 'Telugu', 'author': 'Simha'},
    {'title': 'Title Three', 'subject': 'Biology', 'author': 'NAri'},
    {'title': 'Title Four', 'subject': 'Science', 'author': 'Ramya'},
    {'title': 'Title Five', 'subject': 'Tamil', 'author': 'RamyaKrishna'},
    {'title': 'Title Six', 'subject': 'English', 'author': 'Ramya Sri'},

]

@app.get("/books")
async def getBooks():
    return BOOKS

@app.get("/books/{dynamic_path}")
async def getBook(dynamic_path):
    for book in BOOKS:
        if book.get('title').casefold() == dynamic_path.casefold():
            return book

@app.get("/books/")
async def getBooksQueryParam(param: str):
    book_return = []
    for book in BOOKS:
        if book.get('subject').casefold() == param.casefold():
            book_return.append(book)
    return book_return

@app.get("/books/{dynamic_path}/")
async def getBooksQueryParam(dynamic_path:str, param: str):
    book_return = []
    for book in BOOKS:
        if book.get('title').casefold() == dynamic_path.casefold() and \
            book.get('subject').casefold() == param.casefold():
                book_return.append(book)
    return book_return

@app.post("/book/new_book")
async def addBook(newBook=Body()):
    BOOKS.append(newBook)
    return {
        "message": "Book Added Successfully",
        "Book": newBook
    }

@app.put("/book/update_book/")
async def updateBook(update_book=Body()):
    for i in range(len(BOOKS)):
        BOOKS[i].get("title").casefold() == update_book.get("title").casefold()
        BOOKS[i] = update_book
    return {
        "message": "Book Update Successfully",
        "Book": update_book
    }

@app.delete("/book/delete/{delete_item}")
async def deleteBook(item: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == item.casefold():
            BOOKS.pop(i)
            break
    return {
        "message": "Deleted Successfully"
    }