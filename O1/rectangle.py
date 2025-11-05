import O1.shape

class Rectangle(O1.shape.Shape):

    def __init__(self,x,y):
        O1.shape.Shape.__init__(self)
        self.x = x
        self.y = y

    def area(self):
        return self.x*self.y

