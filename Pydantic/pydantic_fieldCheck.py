from pydantic import BaseModel , EmailStr, Field
class Product(BaseModel):
    title:str=Field(min_length=3,max_length=50)
    price:float=Field(gt=0, lt=100,description="must be Greater than Zero")
    contact_email: EmailStr
item = Product(title='Laptop', price =99.56,contact_email='sale@gmail.com')

class Salary(BaseModel):
    Name:str=Field(min_length=3,max_length=500)
    salary:float=Field(gt=0,lt=90000,description="Salary Must be in between 0-90000")
    contact_email:EmailStr
p1=Salary(Name='Om B', salary=10000,contact_email='om@gmail.com')
#print(p1)

class Person(BaseModel):
    name: str = Field(min_length=3,max_length=500)
    email:EmailStr
    age: int = Field(gt=18,description="Must be older than 18")
p2=Person(name='Om b',email='om@gmail.com',age=19)

#print(p2)

class Student(BaseModel):
    name : str = Field(min_length=1,max_length=30)
    email:EmailStr
    age: int = Field (gt=18,description="Student should be above 18 yrs of age")


sname = str(input("Enter your name: "))
semail = str(input("Enter your email: "))
age = int(input("Enter your Age: "))

entryy = Student(name=sname, email=semail, age=age)