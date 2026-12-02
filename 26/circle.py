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

    def remove_student(self, roll_no):
        student = self.find_student(roll_no)
        if student is not None:
            self.student_list.remove(student)
            return True
        return False

    def display_student(self):
        if not self.student_list:
            print("No students in the list.")
            return
        for student in self.student_list:
            student.display()

    def find_student(self, roll_no):
        for student in self.student_list:
            if student.roll_no == roll_no:
                return student
        return None
    
def menu(system):
    while True:
        print("\n1. Add student")
        print("2. Remove student")
        print("3. View list")
        print("4. Exit")
        choice = input("Enter choice (1-4): ").strip()
        if choice == "1":
            name = input("Enter name: ").strip()
            try:
                roll_no = int(input("Enter roll number: "))
                marks = float(input("Enter marks: "))
            except ValueError:
                print("Invalid input. Roll number must be an integer and marks must be a number.")
                continue
            system.add_student(name, roll_no, marks)
            print("Student added.")
        elif choice == "2":
            try:
                roll_no = int(input("Enter roll number to remove: "))
            except ValueError:
                print("Invalid input. Roll number must be an integer.")
                continue
            if system.remove_student(roll_no):
                print("Student removed.")
            else:
                print("Student not found.")
        elif choice == "3":
            print("\nAll students:")
            system.display_student()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")

def main():
    system = StudentManagementSystem()
    system.add_student("Sarvesh", 1, 34)
    system.add_student("XQZ", 2, 44)
    system.add_student("Krish", 3, 50)
    menu(system)


if __name__ == "__main__":
    main() 
    
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student with roll number", roll_no, "not found.")


def main():
    
    sms = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)
            print("Student added successfully!")
        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_students()
        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)
        elif choice == "4":
            print("Exiting !!!")
            break
        else:
            print("Invalid choice. Please enter from above options")
if __name__ == "__main__":
    main()
    
    

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class EmployeeManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student with roll number", roll_no, "not found.")


def main():
    
    sms = EmployeeManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter ")
            marks = float(input("Enter Employee ID"))
            sms.add_student(name, roll_no, marks)
            print("Employee added successfully!")
        elif choice == "2":
            print("\n--- Employee Records ---")
            sms.display_students()
        elif choice == "3":
            roll_no = input("Enter your salary")
            sms.find_student(roll_no)
        elif choice == "4":
            print("Exiting !!!")
            break
        else:
            print("Invalid choice. Please enter from above options")
if __name__ == "__main__":
    main()
    
    
   
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student with roll number", roll_no, "not found.")


def main():
    
    sms = StudentManagementSystem()
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)
            print("Student added successfully!")

        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
    
    


class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
    def display(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        print("-" * 20)
class EmployeeManagementSystem:
    def __init__(self):
        self.employee_list = []
    def add_employee(self, name, emp_id, salary):
        employee = Employee(name, emp_id, salary)
        self.employee_list.append(employee)
        return True
    def find_employee(self, emp_id):
        for employee in self.employee_list:
            if employee.emp_id == emp_id:
                return employee
        return None
    def remove_employee(self, emp_id):
        employee = self.find_employee(emp_id)
        if employee is not None:
            self.employee_list.remove(employee)
            return True
        return False
    def display_employees(self):
        if not self.employee_list:
            print("No employees in the list.")
            return
        for employee in self.employee_list:
            employee.display()
            
def menu(system):
    while True:
        print("\n1. Add employee")
        print("2. Remove employee")
        print("3. View list")
        print("4. Exit")
        choice = input("Enter choice from above menu:")
        if choice == '1':
            name = input("Enter name:   ")
            try:
                emp_id = int(input("Enter employee ID:"))
                salary = float(input("Enter salary:"))
            except ValueError:
                print("Invalid input. Employee ID must be an integer and salary must be a number.")
                continue
            system.add_employee(name, emp_id, salary)
            print("Employee added.")
        elif choice == '2':
            try:
                emp_id = int(input("Enter employee ID to remove:"))
            except ValueError:
                print("Invalid input. Employee ID must be an integer.")
                continue
            if system.remove_employee(emp_id):
                print("Employee removed.")
            else:
                print("Employee not found.")
        elif choice == '3':
            print("\nAll employees:")
            system.display_employees()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")


def main():
    system = EmployeeManagementSystem()
    system.add_employee("Adesh", 101, 45000)
    system.add_employee("Krish", 102, 52000)
    system.add_employee("Shravani", 103, 39000)
    system.add_employee('Devika', 104 , 35000)

    menu(system)

if __name__ == "__main__":
    main()      '''
    

# shopping where we would display the product and after displaying we would take input from the user just like add to cart then get the final pricing 

class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.product_id}. {self.name} - {self.price:.2f}")


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_to_cart(self, product, quantity):
        if product.product_id in self.items:
            self.items[product.product_id]["quantity"] += quantity
        else:
            self.items[product.product_id] = {
                "product": product,
                "quantity": quantity,
            }

    def display_cart(self):
        if not self.items:
            print("\nYour cart is empty.")
            return

        print("\n--- Your Cart ---")
        for entry in self.items.values():
            prod = entry["product"]
            qty = entry["quantity"]
            line_total = prod.price * qty
            print(f"{prod.name} x {qty} = {line_total:.2f}")

    def calculate_final_pricing(self, tax_rate=0.18):
        subtotal = sum(
            entry["product"].price * entry["quantity"]
            for entry in self.items.values()
        )
        tax = subtotal * tax_rate
        final_total = subtotal + tax
        return subtotal, tax, final_total


def display_products(products):
    print("\n--- Available Products ---")
    for product in products.values():
        product.display()


def shop(products):
    cart = ShoppingCart()

    while True:
        display_products(products)
        print("\nOptions:")
        print("Enter a Product ID to add to cart")
        print("Enter 'v' to view cart")
        print("Enter 'c' to checkout and get final pricing")

        choice = input("Your choice: ").strip().lower()

        if choice == "v":
            cart.display_cart()

        elif choice == "c":
            if not cart.items:
                print("Cart is empty. Add at least one item before checkout.")
                continue

            cart.display_cart()
            subtotal, tax, final_total = cart.calculate_final_pricing(tax_rate=0.18)
            print("-" * 28)
            print(f"Subtotal:    {subtotal:.2f}")
            print(f"GST (18%):   {tax:.2f}")
            print(f"Final Price: {final_total:.2f}")
            print("Thank you for shopping!")
            break

        else:
            try:
                prod_id = int(choice)
            except ValueError:
                print("Invalid input. Enter a valid Product ID, 'v', or 'c'.")
                continue

            if prod_id not in products:
                print("Product ID not found.")
                continue

            try:
                qty = int(input(f"Enter quantity for {products[prod_id].name}: "))
                if qty <= 0:
                    print("Quantity must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid quantity. Enter a whole number.")
                continue

            cart.add_to_cart(products[prod_id], qty)
            print(f"Added {qty} x {products[prod_id].name} to cart.")


def main():
    products = {
        1: Product(1, "Wireless Mouse", 799.0),
        2: Product(2, "Mechanical Keyboard", 2499.0),
        3: Product(3, "USB-C Hub", 1299.0),
        4: Product(4, "Laptop Stand", 999.0),
    }

    shop(products)


if __name__ == "__main__":
    main()