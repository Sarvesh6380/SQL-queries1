from pydantic import BaseModel, ConfigDict


# --- Department ---
class DeptCreate(BaseModel):
    Dept_Name: str
    HOD: str | None = None


class DeptUpdate(BaseModel):
    Dept_Name: str | None = None
    HOD: str | None = None


class DeptResponse(DeptCreate):
    Dept_Id: int
    model_config = ConfigDict(from_attributes=True)


# --- Course ---
class CourseCreate(BaseModel):
    COURSE_name: str
    CREDITS: int


class CourseUpdate(BaseModel):
    COURSE_name: str | None = None
    CREDITS: int | None = None


class CourseResponse(CourseCreate):
    Course_id: int
    model_config = ConfigDict(from_attributes=True)


# --- Student ---
class StudentCreate(BaseModel):
    Student_Name: str
    Gender: str | None = None
    City: str | None = None
    Dept_id: int | None = None
    Admission_year: int | None = None


class StudentUpdate(BaseModel):
    Student_Name: str | None = None
    Gender: str | None = None
    City: str | None = None
    Dept_id: int | None = None
    Admission_year: int | None = None


class StudentResponse(StudentCreate):
    Student_id: int
    model_config = ConfigDict(from_attributes=True)


# --- Enrollment ---
class EnrollmentCreate(BaseModel):
    student_id: int
    Course_id: int
    marks: float | None = None


class EnrollmentUpdate(BaseModel):
    student_id: int | None = None
    Course_id: int | None = None
    marks: float | None = None


class EnrollmentResponse(EnrollmentCreate):
    enroll_id: int
    model_config = ConfigDict(from_attributes=True)