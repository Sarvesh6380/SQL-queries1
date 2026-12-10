from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
import crud
from database import engine, SessionLocal

app = FastAPI(title="University DB CRUD API")

models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/departments/", response_model=schemas.DeptResponse, status_code=201)
def create_department(dept: schemas.DeptCreate, db: Session = Depends(get_db)):
    return crud.create_dept(db, dept)


@app.get("/departments/", response_model=list[schemas.DeptResponse])
def read_departments(db: Session = Depends(get_db)):
    return crud.get_depts(db)


@app.get("/departments/{dept_id}", response_model=schemas.DeptResponse)
def read_department(dept_id: int, db: Session = Depends(get_db)):
    db_dept = crud.get_dept_by_id(db, dept_id)
    if not db_dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return db_dept


@app.put("/departments/{dept_id}", response_model=schemas.DeptResponse)
def update_department(
    dept_id: int, dept: schemas.DeptUpdate, db: Session = Depends(get_db)
):
    updated = crud.update_dept(db, dept_id, dept)
    if not updated:
        raise HTTPException(status_code=404, detail="Department not found")
    return updated


@app.delete("/departments/{dept_id}", response_model=schemas.DeptResponse)
def delete_department(dept_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_dept(db, dept_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Department not found")
    return deleted


@app.post("/courses/", response_model=schemas.CourseResponse, status_code=201)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course)


@app.get("/courses/", response_model=list[schemas.CourseResponse])
def read_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


@app.get("/courses/{course_id}", response_model=schemas.CourseResponse)
def read_course(course_id: int, db: Session = Depends(get_db)):
    db_course = crud.get_course_by_id(db, course_id)
    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course


@app.put("/courses/{course_id}", response_model=schemas.CourseResponse)
def update_course(
    course_id: int, course: schemas.CourseUpdate, db: Session = Depends(get_db)
):
    updated = crud.update_course(db, course_id, course)
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated


@app.delete("/courses/{course_id}", response_model=schemas.CourseResponse)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_course(db, course_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
    return deleted


@app.post("/students/", response_model=schemas.StudentResponse, status_code=201)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


@app.get("/students/", response_model=list[schemas.StudentResponse])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student_by_id(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int, student: schemas.StudentUpdate, db: Session = Depends(get_db)
):
    updated = crud.update_student(db, student_id, student)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated


@app.delete("/students/{student_id}", response_model=schemas.StudentResponse)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_student(db, student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return deleted


@app.post("/enrollments/", response_model=schemas.EnrollmentResponse, status_code=201)
def create_enrollment(
    enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)
):
    return crud.create_enrollment(db, enrollment)


@app.get("/enrollments/", response_model=list[schemas.EnrollmentResponse])
def read_enrollments(db: Session = Depends(get_db)):
    return crud.get_enrollments(db)


@app.get("/enrollments/{enroll_id}", response_model=schemas.EnrollmentResponse)
def read_enrollment(enroll_id: int, db: Session = Depends(get_db)):
    db_enrollment = crud.get_enrollment_by_id(db, enroll_id)
    if not db_enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return db_enrollment


@app.put("/enrollments/{enroll_id}", response_model=schemas.EnrollmentResponse)
def update_enrollment(
    enroll_id: int, enrollment: schemas.EnrollmentUpdate, db: Session = Depends(get_db)
):
    updated = crud.update_enrollment(db, enroll_id, enrollment)
    if not updated:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return updated


@app.delete("/enrollments/{enroll_id}", response_model=schemas.EnrollmentResponse)
def delete_enrollment(enroll_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_enrollment(db, enroll_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return deleted