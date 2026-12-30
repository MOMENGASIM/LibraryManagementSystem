from fastapi import FastAPI
from app.routers import books , members

app = FastAPI(
    title="Library Management System",
    description="A REST API for managing books, members, and loans",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Library Management System API"}

app.include_router(books.router)
app.include_router(members.router)