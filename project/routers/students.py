from fastapi import APIRouter, HTTPException
from models import Student, StudentUpdate
from crud import (
    create_student,
    get_all_students,
    update_student,
    delete_student
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

# ---------------- POST ----------------
@router.post("/")
def add_student(student: Student):
    try:
        create_student(student)
        return {"message": "Student added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------------- GET ----------------
@router.get("/getstudents")
def read_students():
    try:
        return get_all_students()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------------- PUT ----------------
@router.put("/{student_id}")
def modify_student(student_id: int,
                   student: StudentUpdate):
    try:
        update_student(student_id, student)
        return {"message": "Student updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------------- DELETE ----------------
@router.delete("/{student_id}")
def remove_student(student_id: int):
    try:
        delete_student(student_id)
        return {"message": "Student deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
