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