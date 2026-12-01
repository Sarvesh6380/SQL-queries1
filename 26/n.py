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