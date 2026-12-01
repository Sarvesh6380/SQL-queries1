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
obj2.truck_info('Ford')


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

    
