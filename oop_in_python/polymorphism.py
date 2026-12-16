
class Parent:
    def __init__ (self, name):
        self.name=name

    def intro(self):
        print(f"student from parent class; name is : {self.name} ")

class Student(Parent):
    pass 

    
std1=Student("sufyan")

std1.intro()