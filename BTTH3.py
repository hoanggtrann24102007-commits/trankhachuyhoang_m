from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 2,
        "title": "HTML & CSS",
        "author": "Tran Van B",
        "category": "web",
        "year": 2019,
        "is_available": False
    },
    {
        "id": 3,
        "title": "SQL Server",
        "author": "Le Van C",
        "category": "database",
        "year": 2021,
        "is_available": True
    },
]


@app.get("/books/statistics")
def book_statistics():
    total_books = len(books)
    available_books = sum(1 for book in books if book["is_available"])
    borrowed_books = sum(1 for book in books if not book["is_available"])
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }
@app.get("/books/categories")
def book_categories():
    categories = list({book["category"] for book in books})

    return {
        "categories": categories
    }
@app.get("/books/latest")
def latest_book():
    if not books:
        return {
            "message": "No books available"
        }
    return max(books, key=lambda book: book["year"])