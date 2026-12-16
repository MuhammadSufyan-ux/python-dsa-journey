class BankAccount:
    def __init__ (self , balance):
        self.__balance=balance

    def get_balance(self):
        return self.__balance           # not here the parenthesis use in return i write the variable dircetly without ().

    def set_balance(self , new_balance):
        if new_balance >= 0:
            self.__balance=new_balance
        else:
            print("Invalid balance!!!")

account=BankAccount(50000000000000)

print(account.get_balance())      
account.set_balance(4500)
print(account.get_balance())
account.set_balance(-234)























class Student:

    def __init__(self, name, age, marks):

        # Public attribute
        self.name = name

        # Protected attribute
        self._age = age

        # Private attribute
        self.__marks = marks

    # Getter method   
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):

        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated successfully!")

        else:
            print("Invalid marks! Enter between 0 and 100.")

    # Display method
    def display(self):

        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)


# Creating object
student1 = Student("Sufyan", 18, 85)

# Accessing public attribute
print(student1.name)

# Accessing protected attribute (allowed, but conventionally internal)
print(student1._age)

# Accessing private data through getter
print(student1.get_marks())

# Updating private data through setter
student1.set_marks(95)

# Display all information
student1.display()

















class Student:
    def __init__(self, name , age):
        self.name=name
        self.age=age

# create the object for this Student class we write it 
std_1=Student("sufyan" , 18)


 # to change / update the student name and  age we make code like this 
std_1.name="Zaif ur rehman"
std_1.age=35
 # now compiler print the updated data not old first declare because i update it and it is followed by compiler when run the code 
print(std_1.name)  # now i amm accessing the attribute of Student
print(std_1.age)   # same this also 























class Student:
    def __init__(self, name , age):
        self._name=name # _ single underscore store use for protected data 
        self._age=age

# create the object for this Student class we write it 
std_1=Student("sufyan" , 18)


 # to change / update the student name and  age we make code like this 
std_1._name="Zaif ur rehman"
std_1._age=35
 # now compiler print the updated data not old first declare because i update it and it is followed by compiler when run the code 
print(std_1._name)  # now i amm accessing the attribute of Student
print(std_1._age)   # same this also 



# Ye code Python mein run hota hai.

# Lekin _age ka convention batata hai:
# Is attribute ko internal use samjho; direct access karne se pehle class ke intended interface ko prefer karo.

# Single underscore koi access-blocking lock nahi lagata. Ye programmers ke liye warning/convention hai.































class BankAccount:
    def __init__(self, balance):
        self.__balance = balance #double under score use for Private data __ .

account = BankAccount(5000)

print(account.__balance)





# it gave us error because this code has private attribute and no acces.

# Kyun? Python ne __balance ka naam class ke andar transform kar diya, is mechanism ko name mangling kehte hain.
