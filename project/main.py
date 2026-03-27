# main.py

from fastapi import FastAPI
from routers import students

app = FastAPI(
    title="Student Management API",
    description="API with Modular Architecture",
    version="2.0"
)

app.include_router(students.router)
