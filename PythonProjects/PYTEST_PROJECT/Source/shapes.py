import math

class shapes:

    def perimeter(self):
       pass

    def area(selfself):
        pass


class cricle(shapes):

 def __init__(self, radius):
     self.radius =radius


     def area(self):
      return math.pi* self.radius**2


     def perimeter(self):
        return 2*math.pi*self.radius

class Rectangle(shapes):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width*self.height

    def perimeter(self):
        return (self.width*2)+(self.height*2)