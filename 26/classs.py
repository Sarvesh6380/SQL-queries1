'''import math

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
print(" My Course is", c1_name, "of duration", c1_duration," years at ",c1_cname,". Got Admission in",c1_addyr)'''



'''class BankAccount:
    
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance
    
    def deposit(self,amount):
        self.__balance += amt
    
    def withdraw(self, amount):
        self.__balance -= amt
'''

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