import O1.shape

class Circle(O1.shape.Shape):

    def __init__(self, radius):
        super().__init__()
        self.radius = radius

    def area(self):
        return 3,14 * self.radius * self.radius