from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    department: str

students={}
prev_ind=0

app=FastAPI()

@app.get("/")
def home():
    return {"message": "welcome to FastAPI"}

@app.post("/students", status_code=201)
def create_student(student: Student):
    global prev_ind

    prev_ind+=1
    students[prev_ind]=student
    return {"message": "student added successfully", "student": students[prev_ind]}

@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id in students:
        return students[student_id]
    else:
        raise HTTPException(status_code=404, detail="student not found")

# @app.get("/students")
# def get_all_students():
#     return students        

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id in students:
        students[student_id]= student
        return {"message": "updated successfully", "student": students[student_id]}
    else:
        raise HTTPException(status_code=404, detail="student not found")

@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int):
    if student_id in students:
        del students[student_id]
        return 
    else:
        raise HTTPException(status_code=404, detail="student not found")                

# @app.get("/students")
# def filterByDepartment(department: str):
#     res=[]
#     for stds in students.values():
#         if stds.department == department:
#             res.append(stds.name)
#     return res

@app.get("/students")
def filter_students(sort_by : str = "age", department: str = None, age: int = None):
    if sort_by not in ["age", "name"]:
        raise HTTPException(status_code=400, detail="invalid sorting field")
    res=[]
    for stds in students.values():
        if (department is None or stds.department == department) and (age is None or  stds.age == age):
            res.append(stds)
    res.sort(key=lambda x: getattr(x,sort_by),reverse=True)
    return res[skip:limit+skip]        

# @app.get("/students")
# def sortAndPage(sort_by : str = "age", skip: int = 0, limit: int = 10):
#     sortedStudentsByAge = sorted(students.values(), key=lambda x: getattr(x,sort_by), reverse=True)
#     return sortedStudentsByAge[skip:limit+skip]