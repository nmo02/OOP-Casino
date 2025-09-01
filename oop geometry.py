from abc import ABC, abstractmethod
import math

class Geometry(ABC):
    def __init__(self, x,y):
        self.x = x
        self.y = y
        
    @abstractmethod
    def computeArea(self):
        pass
    
    @abstractmethod
    def computePerimeter(self):
        pass
    
    def __str__(self):
        return self.x, self.y

class Circle(Geometry):
    def __init__(self, x,y, radius):
        self.x = x
        self.y = y
        self.radius = radius

    def computeArea(self):
        return(self.radius * self.radius * math.pi)
        
    def computePerimeter(self):
        return(2 * self.radius * math.pi)
    
    def __str__(self):
        return self.x, self.y, self.radius

class Rectangle(Geometry):
    def __init__(self, x,y, length, height):
        self.x = x
        self.y = y
        self.length = length
        self.height = height

    def computeArea(self):
        return(self.length * self.height)
        
    def computePerimeter(self):
        return(2 * (self.height + self.length))
    
    def __str__(self):
        return self.x, self.y, self.length, self.height
