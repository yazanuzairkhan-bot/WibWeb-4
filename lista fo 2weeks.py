class square:
    def __init__(self,side):
        self.side=side
    def area(self):
        print(f"The area of the square's side lenghth is {self.side} and the  {self.side*self.side} ")
    def perimeter(self):
        print(f"the perimeter of the square is {self.side} so the answer is {self.side*4}")

object=square(2)
object.area()
object.perimeter()