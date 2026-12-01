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