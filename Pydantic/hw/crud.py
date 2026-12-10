from sqlalchemy.orm import Session
import models
import schemas


# ================= DEPARTMENTS =================
def create_dept(db: Session, dept: schemas.DeptCreate):
    db_dept = models.Department(**dept.model_dump())
    db.add(db_dept)
    db.commit()
    db.refresh(db_dept)
    return db_dept


def get_depts(db: Session):
    return db.query(models.Department).all()


def get_dept_by_id(db: Session, dept_id: int):
    return db.query(models.Department).filter(models.Department.Dept_Id == dept_id).first()


def update_dept(db: Session, dept_id: int, dept_data: schemas.DeptUpdate):
    db_dept = get_dept_by_id(db, dept_id)
    if not db_dept:
        return None
    for key, value in dept_data.model_dump(exclude_unset=True).items():
        setattr(db_dept, key, value)
    db.commit()
    db.refresh(db_dept)
    return db_dept


def delete_dept(db: Session, dept_id: int):
    db_dept = get_dept_by_id(db, dept_id)
    if not db_dept:
        return None
    db.delete(db_dept)
    db.commit()
    return db_dept


# ================= COURSES =================
def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(**course.model_dump())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def get_courses(db: Session):
    return db.query(models.Course).all()


def get_course_by_id(db: Session, course_id: int):
    return db.query(models.Course).filter(models.Course.Course_id == course_id).first()


def update_course(db: Session, course_id: int, course_data: schemas.CourseUpdate):
    db_course = get_course_by_id(db, course_id)
    if not db_course:
        return None
    for key, value in course_data.model_dump(exclude_unset=True).items():
        setattr(db_course, key, value)
    db.commit()
    db.refresh(db_course)
    return db_course


def delete_course(db: Session, course_id: int):
    db_course = get_course_by_id(db, course_id)
    if not db_course:
        return None
    db.delete(db_course)
    db.commit()
    return db_course


# ================= STUDENTS =================
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.StudentInfo(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_students(db: Session):
    return db.query(models.StudentInfo).all()


def get_student_by_id(db: Session, student_id: int):
    return (
        db.query(models.StudentInfo)
        .filter(models.StudentInfo.Student_id == student_id)
        .first()
    )


def update_student(db: Session, student_id: int, student_data: schemas.StudentUpdate):
    db_student = get_student_by_id(db, student_id)
    if not db_student:
        return None
    for key, value in student_data.model_dump(exclude_unset=True).items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = get_student_by_id(db, student_id)
    if not db_student:
        return None
    db.delete(db_student)
    db.commit()
    return db_student


# ================= ENROLLMENTS =================
def create_enrollment(db: Session, enrollment: schemas.EnrollmentCreate):
    db_enrollment = models.Enrollment(**enrollment.model_dump())
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


def get_enrollments(db: Session):
    return db.query(models.Enrollment).all()


def get_enrollment_by_id(db: Session, enroll_id: int):
    return (
        db.query(models.Enrollment)
        .filter(models.Enrollment.enroll_id == enroll_id)
        .first()
    )


def update_enrollment(
    db: Session, enroll_id: int, enrollment_data: schemas.EnrollmentUpdate
):
    db_enrollment = get_enrollment_by_id(db, enroll_id)
    if not db_enrollment:
        return None
    for key, value in enrollment_data.model_dump(exclude_unset=True).items():
        setattr(db_enrollment, key, value)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


def delete_enrollment(db: Session, enroll_id: int):
    db_enrollment = get_enrollment_by_id(db, enroll_id)
    if not db_enrollment:
        return None
    db.delete(db_enrollment)
    db.commit()
    return db_enrollment