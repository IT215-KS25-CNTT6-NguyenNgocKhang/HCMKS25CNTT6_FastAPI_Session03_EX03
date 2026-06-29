from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]

@app.get('/books/statistics')
def get_statistics():  
    available_books = []
    for book in books:
        if book.get("is_available") == True:
            available_books.append(book) 

    borrowed_books = []
    for book in books:
        if book.get("is_available") == False:
            borrowed_books.append(book) 

    return {
        "total_books": len(books),
        "available_books": len(available_books),
        "borrowed_books": len(borrowed_books)
    }

@app.get('/books/categories')
def get_books_categories():
    categories = list({book["category"] for book in books})
    return {"categories": categories}

@app.get('/books/latest')
def get_books_latest():
    if not books:
        return {"message": "No books available"}
    
    latest_book = max(books, key=lambda x: x["year"])
    return latest_book

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)