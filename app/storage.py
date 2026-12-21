from app.schemas import Student

students: dict[int,Student] = {}
prev_ind=0

def create_student(student: Student):
    global prev_ind
    prev_ind+=1

    students[prev_ind]=student
    return students[prev_ind]

def get_student(student_id: int):
    if student_id in students:
        return students[student_id]
    else:
        return None    

def update_student(student_id: int, student: Student):
    if student_id in students:
        students[student_id]=student
        return students[student_id]
    else:
        return None

def delete_students(student_id: int):
    if student_id in students:
        del students[student_id]
        return True
    else:
        return False                

def filter_students(sort_by : str = "age", department: str = None, age: int = None, limit: int = 10, skip: int = 0):
    if sort_by not in ["age", "name"]:
        return None
    res=[]
    for stds in students.values():
        if (department is None or stds.department == department) and (age is None or  stds.age == age):
            res.append(stds)
    res.sort(key=lambda x: getattr(x,sort_by),reverse=True)
    return res[skip:limit+skip]        