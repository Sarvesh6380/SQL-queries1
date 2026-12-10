from sqlalchemy.orm import Session
import models
import schemas


def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = models.Employee(
        FirstName=employee.FirstName,
        Email=employee.Email,
        Salary=employee.Salary,
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employees(db: Session):
    return db.query(models.Employee).all()

def get_employee(db: Session,emp_id:int):
    return db.query(models.Employee).filter(
        models.Employee.EmployeeID==emp_id).first()

def update_employee(db: Session, emp_id: int, employee: schemas.EmployeeCreate):
    db_employee = db.query(models.Employee).filter(
        models.Employee.EmployeeID == emp_id).first()
    
    if db_employee:
        db_employee.FirstName = employee.FirstName
        db_employee.Email = employee.Email
        db_employee.Salary = employee.Salary
        db.commit()
        db.refresh(db_employee)
    return db_employee

def delete_employee(db: Session, emp_id: int):
    db_employee = db.query(models.Employee).filter(
        models.Employee.EmployeeID == emp_id).first()
    
    if db_employee:
        db.delete(db_employee)
        db.commit()
    return db_employee
