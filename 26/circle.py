import math

class Shape:
    pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def cal_area(self):
        return math.pi * self.r * self.r

    def cal_peri(self):
        return 2 * math.pi * self.r


r = 4
c1 = Circle(r)

c_area = round(c1.cal_area(), 2)
c_peri = round(c1.cal_peri(), 2)

print("Area:", c_area)
print("Perimeter:", c_peri)