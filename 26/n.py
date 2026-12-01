##########
student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}
print(student)
print(student["Age"])

###########
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}
print(products["Mouse"])
products["Keyboard"] = 1200
print(products)

##########
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"
print(calculate_grade(82)) 


##########
def reverse_number(n):
    sign = -1 if n < 0 else 1
    reversed_digits = int(str(abs(n))[::-1])
    return sign * reversed_digits

print(reverse_number(12345))  
print(reverse_number(-670))  





# class

class Person :

    def __init__(self,name,age):
        self.name =name
        self.age = age
    
    
p1 = Person("Sonal",10)
p_name= p1.name
p_age=p1.age
print("Name = ",p_name)
print("Age = ",p_age)

#class

class Circle:
    pi = 3.14

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return self.pi * (self.radius ** 2)


radius = float(input("Enter radius: "))
circle = Circle(radius)
area = circle.calculate_area()

print("Area =", area)


import math

class Circle:
    pi = 3.14

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius * self.radius


radius = float(input("Enter radius: "))
circle = Circle(radius)
area = circle.calculate_area()

print("Area =", area)


class Course_info:
    
    def __init__(self,collegeName,courseName,duration,admission_year):
        self.collegeName = collegeName
        self.courseName = courseName
        self.duration = duration
        self.admission_year=admission_year
        
        
c1=Course_info("Saraswati","CSE(AIML)",4,2024)
c1_name=c1.courseName
c1_cname=c1.collegeName
c1_duration=c1.duration
c1_addyr=c1.admission_year
print(" My Course is", c1_name, "of duration", c1_duration," years at ",c1_cname,". Got Admission in",c1_addyr)

#

class Bank:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no
        self.bal = bal
    
    def deposite(self, amount):
        self.bal = bal+amount
        print("Balance =",self.bal)
        
ac_no =1000
bal = 2000
amount = 3000

b1 = Bank(ac_no, bal)
b1.deposite(amount) 


# calculator using function 
# calculator using function
class Calculator:
    
    def __init__(self,int_a,int_b):
        self.int_a=int_a
        self.int_b=int_b
        
    def add(self):
        return self.int_a + self.int_b
    
    
    def sub(self):
        return self.int_a - self.int_b
    
    
    def mul(self):
        return self.int_a * self.int_b
    
    
    def div(self):
        return self.int_a / self.int_b
    
cal=Calculator(int(input("Enter a numbers:")),int(input("Enter another number for calculation:")))

'''cal.add()
cal.sub()
cal.mul()
cal.div()'''

isRunning = True
while True:
    print("Enter your choice \n 1: Addition  \n 2: Substraction , \n 3: Multiplication  \n 4: Division \n 5:Exiting ")
    try:
        c = int(input())
        if(c == 1):
            print("Addition:",cal.add())
        elif(c == 2):
            print("Substraction:", cal.sub())
        elif(c == 3):
            print("Multiplication", cal.mul())
        elif(c == 4):
            print("Division:", cal.div())
        elif(c == 5):
            print("Exiting...")
            break
        else:
            print("Select the option from menu")
    except ValueError:
        print("Enter Numerical value")
        
        
        
# Inheritance 

'''import math

class Shape:
    pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def cal_area(self):
        return math.pi * self.r * self.r

    def cal_peri(self):
        return 2 * math.pi * self.r


r = int(input("Enter Radius to calculate: "))
c1 = Circle(r)

c_area = round(c1.cal_area(), 2)
c_peri = round(c1.cal_peri(), 2)

print("Area:", c_area)
print("Perimeter:", c_peri)

# calculator using function
class Calculator:
    
    def __init__(self,int_a,int_b):
        self.int_a=int_a
        self.int_b=int_b
        
    def add(self):
        return self.int_a + self.int_b
    
    
    def sub(self):
        return self.int_a - self.int_b
    
    
    def mul(self):
        return self.int_a * self.int_b
    
    
    def div(self):
        return self.int_a / self.int_b
    
cal=Calculator(int(input("Enter a numbers:")),int(input("Enter another number for calculation:")))

cal.add()
cal.sub()
cal.mul()
cal.div()

isRunning = True
while True:
    print("Enter your choice \n 1: Addition  \n 2: Substraction , \n 3: Multiplication  \n 4: Division \n 5:Exiting ")
    try:
        c = int(input())
        if(c == 1):
            print("Addition:",cal.add())
        elif(c == 2):
            print("Substraction:", cal.sub())
        elif(c == 3):
            print("Multiplication", cal.mul())
        elif(c == 4):
            print("Division:", cal.div())
        elif(c == 5):
            print("Exiting...")
            break
        else:
            print("Select the option from menu")
    except ValueError:
        print("Enter Numerical value")  
        
class Animal:
    def __init__(self, name, legs):
        self.name = name
        self.legs = legs
class Dog(Animal):
    def __init__(self, name, dog_breed, legs):
        super().__init__(name, legs)
        self.dog_breed = dog_breed
    def display(self):
        print(f"Name: {self.name}, Breed: {self.dog_breed}, Legs: {self.legs}")

a1 = Animal("Bear", 2)
d1 = Dog("Bruno", "German Shepherd", 4)
print(f"Animal: {a1.name}, Legs: {a1.legs}")
d1.display()

class Company:
    def get_company_name(self):
        print("In parent class company")
        return 'Google'
    
class Employee(Company):
    def info(self):
        c_name = super().get_company_name()
        print("Krish works at", c_name)
        
emp = Employee()
emp.info()
emp.get_company_name()

            
class Vehicle:
    def Vehicle_info(self):
        print("Inside Vehicle class")
class Car(Vehicle):
    def car_info(self):
        print("In child class Car")

class SportsCar(Car):
    def sports_car_info(self):
        print("In grand child class SportsCar")

s1 = SportsCar()
s1.sports_car_info()
s1.car_info()
s1.Vehicle_info()


class Mother:
    def mother_name(self):
        print("XQC")

class Father(Mother):
    def father_name(self):
        print("Sarvesh")
    
class Son(Father):
    def son_name(self):
        print("Om")
        
m1 = Son()
m1.son_name()
m1.father_name()
m1.mother_name()
class Person:
    def person_info(self,name,age):
        print('Inside Person class')
        print('Name:',name,'\t Age:',age)

class Company:
    def company_info(self, company_name , location):
        print('Inside Company class')
        print('Name:', company_name, '\t location',location)
    
class Employee(Person,Company):
    def Employee_info(self, salary, skill):
        print('Inside Employee class')
        print('Salary:', salary, '\t Skill:', skill)
        
emp= Employee()
emp.Employee_info(100000,'Python')
emp.company_info('Google','BKC')
emp.person_info('Sarvesh',22)

class Vehicle:
    def info(self):
        print ("This is Vehicle")
        
class Car(Vehicle):
    def car_info(self,name):
        print("Car name is :", name)
    
class Truck(Vehicle):
    def truck_info(self,name):
        print("Truck name is:", name)
        
obj1= Car()
obj1.info()
obj1.car_info('BMW')

obj2 = Truck()
obj2.info()
obj2.truck_info('Ford')'''



# studentmanagementsystem

class Student:
    def __init__(self, name, roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    
    def display(self):
        print("Name:",self.name)
        print("Roll number:", self.roll_no)
        print("Marks:", self.marks)
    
class StudentManagementSystem:
    def __init__(self):
        self.student_list=[]
        
    
    def add_student(self,name,roll_no,marks):
        student = Student(name,roll_no,marks)
        self.student_list.append(student)
        return True
        
    def display_student(self):
        for student in self.student_list:
            student.display()
            
    def find_student(self,roll_no):
        for student in self.student_list:
            if student.roll_no == roll_no:
                return student
        return None
    
            
def main():
    system = StudentManagementSystem()
    system.add_student('Sarvesh',1,34)
    system.add_student('XQZ',2,44)
    system.add_student('Krish',3,50)
    c=int(input("Enter roll_no to check :"))
    found = system.find_student(c)
    found.display()
    system.display_student()


if __name__ == '__main__':
    main()
    

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.student_list = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.student_list.append(student)
        return True

    def display_student(self):
        for student in self.student_list:
            student.display()

    def find_student(self, roll_no):
        for student in self.student_list:
            if student.roll_no == roll_no:
                return student
        return None


def main():
    system = StudentManagementSystem()
    system.add_student("Sarvesh", 1, 34)
    system.add_student("XQZ", 2, 44)
    system.add_student("Krish", 3, 50)

    c = int(input("Enter roll_no to check: "))
    found = system.find_student(c)

    if found:
        print("Student found:")
        found.display()
    else:
        print("Student not found.")

    print("All students:")
    system.display_student()


if __name__ == "__main__":
    main()'''