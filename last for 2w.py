class rectangle:
    def __init__(self,lenghth,width):
        self.lenghth=lenghth
        self.width=width
    def area(self):
        print(f"The area of a rectangle's length {self.lenghth} and {self.width} is {self.lenghth*self.width}")
object=rectangle(7,2)
object.area()