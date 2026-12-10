from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Department(Base):
    __tablename__ = "dept"

    Dept_Id = Column(Integer, primary_key=True, index=True)
    Dept_Name = Column(String(100), nullable=False)
    HOD = Column(String(100), nullable=True)

    students = relationship("StudentInfo", back_populates="department")


class Course(Base):
    __tablename__ = "courses"

    Course_id = Column(Integer, primary_key=True, index=True)
    COURSE_name = Column(String(100), nullable=False)
    CREDITS = Column(Integer, nullable=False)

    enrollments = relationship("Enrollment", back_populates="course")


class StudentInfo(Base):
    __tablename__ = "student_info1"

    Student_id = Column(Integer, primary_key=True, index=True)
    Student_Name = Column(String(100), nullable=False)
    Gender = Column(String(20), nullable=True)
    City = Column(String(100), nullable=True)
    Dept_id = Column(Integer, ForeignKey("dept.Dept_Id"), nullable=True)
    Admission_year = Column(Integer, nullable=True)

    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student")


class Enrollment(Base):
    __tablename__ = "enrollments"

    enroll_id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("student_info1.Student_id"), nullable=False)
    Course_id = Column(Integer, ForeignKey("courses.Course_id"), nullable=False)
    marks = Column(Float, nullable=True)

    student = relationship("StudentInfo", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")