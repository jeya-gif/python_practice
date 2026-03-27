from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pyodbc

app = FastAPI(
    title="Student Management API",
    description="API for storing student data into SQL Server database",
    version="1.0"
)

# -----------------------------
# Database Connection Function
# -----------------------------
def get_db_connection():
    server = 'MIRAL\\SQLEXPRESS'
    database = 'MyDatabase'

    try:    
        conn = pyodbc.connect(
            'DRIVER={SQL Server};'
            f'SERVER={server};'
            f'DATABASE={database};'
            'Trusted_Connection=yes;'
        )
        return conn
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------
# Pydantic Model (Request Body)
# -----------------------------
class Student(BaseModel):
    name: str
    age: int
    department: str


# -----------------------------
# POST API
# -----------------------------
@app.post("/students/", status_code=201)
def add_student(student: Student):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO Students (Name, Age, Department)
        VALUES (?, ?, ?)
        """

        cursor.execute(query, (student.name, student.age, student.department))
        conn.commit()

        cursor.close()
        conn.close()

        return {"message": "Student added successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------
# GET API
# -----------------------------
@app.get("/students/")
def get_students():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Students")
        rows = cursor.fetchall()

        students = []
        for row in rows:
            students.append({
                "id": row[0],
                "name": row[1],
                "age": row[2],
                "department": row[3]
            })

        cursor.close()
        conn.close()

        return students

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
