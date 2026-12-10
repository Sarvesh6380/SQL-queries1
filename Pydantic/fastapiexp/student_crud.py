from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float


students = []


@app.post("/students/")
async def create_student(student: Student):
    students.append(student)
    return {"message": "Student created", "student": student}


@app.get("/students/")
async def read_all_students():
    return students


@app.get("/students/{roll_no}")
async def read_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s
    return {"Error": "Student not found"}


@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):
    for i, s in enumerate(students):
        if s.roll_no == roll_no:
            students[i] = student
            return {"Message": "Student updated", "item": student}
    return {"Error": "Student not found"}

@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for i, s in enumerate(students):
        if s.roll_no == roll_no:
            deleted_student = students.pop(i)
            return {"Message": "Student deleted", "item": deleted_student}
    return {"Error": "Student not found"}