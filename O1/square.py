import O1.shape

class Square(O1.shape.Shape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2
