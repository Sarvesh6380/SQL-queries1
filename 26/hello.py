# if condition
i =int(input("Enter number for comparision:"))
y =int(input("Enter your age:"))

print(i>y)

if (true):
    print("Allowed to vote")
else:
    print("Growup Man")  


# if condition with input
y =int(input("Enter your age:"))   

if (y>17):
    print("Allowed to vote")
else:
    print("Growup Man")
    
#Variable conditioning 

age=int(input("Enter Your age:"))
c=int(input("Are You Indian:(1/0):"))
a=18

if(c==1):
    if(c>17):
        print("Your eligible")
elif(c>21):
    print("Your eligible")
else:
    print("Grow-UP kiddo")
    
    
#Balance

min_bal=2000
bal=8000
with_amt=int(input("Enter amount to withdraw:"))
b=with_amt-bal
if(with_amt>bal):
    print("Insufficient Balance")
elif((bal-with_amt)<min_bal):
    print("Maintain Minimum Balance")
else:
    print("Transaction Completed")
    
    
    
#math operation 

a=int(input("Enter a Number (a) for Math operation: \n"))
b=int(input("Enter a Number (b) for Math operation: \n"))
c=int(input("Enter the operation to perform \n 1: Addition \n 2: Subtraction \n 3: Multiplication \n 4: Division \n:"))

match(c):
    case 1:
        print(result = a+b)
    case 2:
        print(result = a-b)
    case 3:
        print(result = a*b)
    case 4:
        print(result = a//b)
    case _:
        print("Incorrect Input")




#bank 
bal=10000
c=int(input("Enter the operation to perform \n 1: Check Balance \n 2: Amount to be withdraw \n 3: Deposit \n: 4:To Exit"))
isRunning=True
while(isRunning):
    match(c):
        case 1:
            print(bal)
            break
        case 2:
            with_amt=int(input("Enter amount to withdraw: \n"))
            if(with_amt>bal):
                print("Insufficient Balance")
            else:
                print("Transaction completed")
            break
        case 3:
            dep=int(input("Enter amount to Deposit: \n "))
            bal+=dep
            print("new balance:\t" +str(bal))
            break
        case 4:
            isRunning=False
            print("Exiting")
        case _:
            print("Incorrect Input")
            break
        
#correct banking application 
bal = 10000
isRunning = True
while isRunning:
    c = int(input("Enter the operation to perform \n 1: Check Balance \n 2: Amount to be withdraw \n 3: Deposit \n 4: To Exit \n"))
    match c:
        case 1:
            print(bal)
        case 2:
            with_amt = int(input("Enter amount to withdraw: \n"))
            if with_amt > bal:
                print("Insufficient Balance")
            else:
                bal -= with_amt
                print("Transaction completed")
                print("new balance:\t" + str(bal))
        case 3:
            dep = int(input("Enter amount to Deposit: \n "))
            bal += dep
            print("new balance:\t" + str(bal))
        case 4:
            isRunning = False
            print("Exiting...")
        case _:
            print("Incorrect Input")
            
            
#same shit with function usage

balance = 10000
def deposit(balance):
    dep=int(input("Enter amount to deposit: \t"))
    balance += dep
    print("Current Balance:" +str(balance))
    return balance

def withdraw(balance):
    with_amt = int(input("Enter amount to withdraw: \n"))
    if with_amt > balance:
        print("Insufficient Balance")
    else:
        balance -= with_amt
        print("Transaction completed")
        print("new balance: \t" + str(balance))
    return balance
isRunning = True
while isRunning:
    c = int(input("Enter the operation to perform \n 1: Check Balance \n 2: Deposit \n 3: Amount to be withdraw \n 4: To Exit \n"))
    match c:
        case 1:
            print(balance)
        case 2:
            balance = deposit(balance)
        case 3:
            balance = withdraw(balance)
        case 4:
            isRunning = False
            print("Exiting...")
        case _:
            print("Incorrect Input")

##################################################################################################################################

#same shit with try method

balance = 10000
def deposit(balance):
    dep=int(input("Enter amount to deposit: \t"))
    balance += dep
    print("Current Balance:" +str(balance))
    return balance

def withdraw(balance):
    with_amt = int(input("Enter amount to withdraw: \n"))
    if with_amt > balance:
        print("Insufficient Balance")
    else:
        balance -= with_amt
        print("Transaction completed")
        print("new balance: \t" + str(balance))
    return balance
isRunning = True
while True:
    print("Bank Menu:\n")
    print("Enter the operation to perform \n")
    print("1: Check Balance")
    print("2: Amount to Withdraw")
    print("3: Amount to Deposit")
    print("4: To Exit")
    
    try:
        c = int(input())
        if(c == 1):
            print(balance)
        elif(c == 2):
            balance = deposit(balance)
        elif(c == 3):
            balance = withdraw(balance)
        elif(c == 4):
            print("Exiting...")
            break
        else:
            print("Select the option from menu")
    except ValueError:
        print("Enter Numerical value")
        
        
        
# Zero division exception
try:
    a = float(input("Enter any number "))
    result = 10/a 
    print(result)
except ZeroDivisionError:
    print('0')
except ValueError:
    print("Enter numerical value")
except NameError:
    print("Variable not declared")
finally:
    print("Completed")



# loops

for x in range(5):
    print(x)
    
for y in range(10,30):
    sum =+y
    print (sum)
    
for x in range(10,20,2):
    print(x)
    

# List usage

stu_list=['Adesh','Aditi','Shravani','Devika','Akansha']
print(stu_list[-1])
stu_list.append('Krish')
stu_list.append('Aditi')
print(stu_list)
stu_list[1] ='Sarvesh'

for student in stu_list:
    print(student)
   
emp_list=['Adesh','Aditi','Shravani','Devika','Akansha']
emp_list.append('Sarvesh')
for emp in emp_list:
    print(emp)
emp_list.remove('Sarvesh')
for emp in emp_list:
    print(emp)
del emp_list[4]

# dictionaries

stu_dict= {
    'roll_no': 12,
    'name':'Adesh',
    'std': 13,
    'marks' : 100
}

print(stu_dict)

roll = stu_dict['roll_no']
print("Roll_no = ",roll)

roll_get = stu_dict.get("roll_no")
print("by using get function:",roll_get)

stu_dict ['School'] ='Saraswati'
print(stu_dict)

allkeys = stu_dict.keys()
print(allkeys)

allValues=stu_dict.values()
print(allValues)

for stu_key in stu_dict.keys():
    print(stu_key)

for stu_val in stu_dict.values():
    print(stu_val)

stu_dict['marks']= 90


#emp 
emp_dict ={
    'emp_id' : 101 ,
    'emp_name' : 'Adesh',
    'emp_dept' : 'SDE',
    'emp_salary' : 15000 ,
    'emp_exp' : '1 year'
}
# Q1 add new key value pair emp_joinDT :2025

emp_dict ['emp_joinDT'] = 2025

# Q2 print employees dept NameError

name = emp_dict['emp_name']
print(name)
    

# Q3 print all keys / one by one 

'''emp_keys =emp_dict.keys()
print(emp_keys )'''

for emp_key in emp_dict.keys():
    print('\t',emp_key)
# Q4 print all values / one by one 

'''emp_values=emp_dict.values()
print(emp_values)'''

for emp_value in emp_dict.values():
    print('\t',emp_value)


#Decorator @add_example

def add_example(func):
    def wrapper(*args, **kwargs):
        print("Addition:")
        return func(*args, **kwargs)
    return wrapper


@add_example
def add(num1, num2):
    print("Result:", num1 + num2)


num1 = int(input("Enter a Number:\n"))
num2 = int(input("Enter another number: "))
add(num1, num2)

#
def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def my_function():
    return "Hello world"

@changecase
def other_function():
    return "bye bye"

print(my_function())
print(other_function())

#
import random
print("----Rock Paper Scissor----")
Rock = 1
Paper = 2
Scissor = 3
while True:
    print("\n--------YOU VS AI---------")
    b = random.randint(1, 3)
    try:
        a = int(input("Enter your input (0 to quit)\n1. Rock\t2. Paper\t3. Scissor\n: "))
    except ValueError:
        print("Please enter a valid number.")
        continue
    if a == 0:
        print("Thanks for playing!")
        break
    if a == b:
        print("Draw!! Both have selected Same Option")
    elif (a == Rock and b == Paper) or (a == Paper and b == Scissor) or (a == Scissor and b == Rock):
        print("AI Wins! ")
    else:
        print("You Win! ")




