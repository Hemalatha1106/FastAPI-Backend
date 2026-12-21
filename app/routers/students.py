from fastapi import APIRouter, HTTPException
from app.schemas import Student
from app import storage

router = APIRouter(prefix="/students", tags=["students"])

@router.get("/{student_id}")
def get_student(student_id: int):
    student=storage.get_student(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="student not found")
    else:
        return {"student": student, "message": "student fetched successfully"}

@router.post("/")
def create_student(student: Student):
    res=storage.create_student(student)
    if res is None:
        raise HTTPException(status_code=400, detail="can't create an user")
    else:
        return {"student": res, "message": "student added successfully"}

@router.put("/{student_id}")
def update_student(student_id: int, student: Student):
    student=storage.update_student(student_id,student)
    if student is None:
        raise HTTPException(status_code=404, detail="student not found")
    else:
        return {"student": student, "message": "student updated successfully"}

@router.get("/")
def filter_students(sort_by: str = "age", department: str = None, age: int = None, limit: int = 10, skip: int = 0):
    students=storage.filter_students(sort_by,department,age,limit,skip)
    return {"student": students, "message": "student fetched successfully"}

@router.delete("/{student_id}")
def delete_student(student_id: int):
    res=storage.delete_students(student_id)
    if not res:
        raise HTTPException(status_code=404, detail="student not found")
    return {"message": "student deleted successfully"}                    