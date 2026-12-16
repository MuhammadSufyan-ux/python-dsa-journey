# here i use and repeat same code for all three classes but in programming we not use like these repetitive and boring code and logic
class Student:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def show_info(self):
        print(self.name, self.age, self.email)


class Teacher:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def show_info(self):
        print(self.name, self.age, self.email)


class Admin:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def show_info(self):
        print(self.name, self.age, self.email)













# this is only the synthax code

class ParentClass:
    pass

class ChildClass(ParentClass):
    pass
    











# now we create the first one class named person and then take inhirite from this main class for another all class in whcih our required attribute find same 
class Person:
    def __init__(self , name , age , email , cnic):
        self.name=name
        self.age=age
        self.email=email
        self.cnic=cnic

    def show_info(self):
        print(f"Name : " , {self.name})
        print(f"Age : " , {self.age})
        print(f"Email : " , {self.email})
        print(f"CNIC : " , {self.cnic})


class Admin(Person):
    pass

class Teacher(Person):
    pass

class Student(Person):
    
    pass

    
std_1=Student("Sufyan" , 19 , "sufyan@gmail.com" , 1620199050921)
adm_1=Admin("Zaif U Rehman " , 38 ,"zaif@gmail.com", 1621072183798)
tchr_1=Teacher("Umair" , 26 , "umair@gmail.com" , 1971987321837)

# to create multiple object you recieve multiple data 
tchr_1=Teacher("Umair" , 26 , "umair@gmail.com" , 1971987321837)
tchr_1=Teacher("Umair" , 26 , "umair@gmail.com" , 1971987321837)
tchr_1=Teacher("Umair" , 26 , "umair@gmail.com" , 1971987321837)



print("-----This is student_1 Information-----")
std_1.show_info()
print("\n")
print("-----This is teacher_1 Information-----")
adm_1.show_info()
print("\n")
print("-----This is admin_1 Information-----")
tchr_1.show_info()
print("\n")
print("-----This is admin_1 Information-----")
tchr_1.show_info()
print("\n")
print("-----This is admin_1 Information-----")
tchr_1.show_info()
print("\n")
print("-----This is admin_1 Information-----")
tchr_1.show_info()
print("\n")

# look at code that admin , teacher and student class take inhiritance from main class of person
        



































# we are aslo able to call and create object for one by one seprately 


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"My age is {self.age}.")


class Student(Person):
    def study(self):
        print(f"{self.name} is studying Python.")


class Teacher(Person):
    def teach(self):
        print(f"{self.name} is teaching Python.")


student1 = Student("Sufyan", 16)
teacher1 = Teacher("Ahmad", 30)

student1.introduce()
student1.study()

print("--------")

teacher1.introduce()
teacher1.teach()
















class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, roll_no):
        self.roll_no = roll_no


student1 = Student(101)

print(student1.roll_no)
print(student1.name)


# Error kyun aaya?
# Jab humne Student ke andar apna __init__() banaya, toh Python ne object initialization ke liye child ka constructor use kiya.

# Parent ka constructor automatically execute nahi hua.

# Isliye:
# - roll_no initialize hua.
# - name initialize nahi hua.
# - age initialize nahi hui.
# Important: Child constructor define karne ka matlab ye nahi ke parent constructor bhi automatically call ho jayega.