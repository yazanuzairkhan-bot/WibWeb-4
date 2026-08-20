class student():

    def __init__(self,name,yearin,gender,age,group):
        self.name=name
        self.yearin=yearin
        self.gender=gender
        self.age=age
        self.group=group
    def displayitems(self):
        print(f"My name is {self.name}, am in {self.yearin} I'm a {self.gender} who's age is {self.age} years old and I'm in class {self.group} ")
object=student("Uzair","year 5","male","10","5T")

object1=student("James","year 5","male","10","No data")
object.displayitems()

object1.displayitems()
