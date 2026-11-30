'''1. Create a class named as Dog 
Send its name and breed as parameters to object and print . 
Create 5 objects of dog class and print values .'''

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print(f"Name: {self.name}, Breed: {self.breed}")


d1 = Dog("Bruno", "Labrador")
d2 = Dog("Max", "German Shepherd")
d3 = Dog("Bella", "Golden Retriever")
d4 = Dog("Rocky", "Beagle")
d5 = Dog("Coco", "Poodle")

for dog in (d1, d2, d3, d4, d5):
    dog.display()
    

'''2. Create a class Car . Initialize its attributes - name, brand, color, year 
Print all details and if year is less than 2000 print “ {car name } should go in scrap .'''

class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display_details(self):
        print(f"Name: {self.name}, Brand: {self.brand}, Color: {self.color}, Year: {self.year}")
        if self.year < 2000:
            print(f"{self.name} should go in scrap")


car1 = Car("800", "Maruti Suzuki", "White", 1996)
car2 = Car("Nexon", "Tata", "Blue", 2023)

car1.display_details()
car2.display_details()