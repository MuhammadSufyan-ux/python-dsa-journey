class Student:
    def __init__(self , name , age , roll_no): #self represent the current object
        self.name= name 
        self.age=age
        self.roll_no=roll_no

    def introduce(self): #here the introduce is the instance method 
        print(f"My name is {self.name} , I am {self.age} years old and my roll number is: {self.roll_no} . Thank You!!!....")


student1=Student("Sufyan" ,19 , 32)
student2=Student("Slaman" , 32 , 97)


student1.introduce()