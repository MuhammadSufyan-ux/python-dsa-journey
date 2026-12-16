class Student:
    
    
    school="GIKI"
      #we call new_school without creating the object , for time and memeory management .2
    @classmethod  
    def show_school(cls):
        print(cls.school)

Student.show_school()

# # This is updating scool method in class method
class Student:
    new_school="GIKI"
    @classmethod  # change method to class method ok guy's
    def change_school(cls, new_school):
        cls.school = new_school

print("This is your new university: " ,Student.new_school)