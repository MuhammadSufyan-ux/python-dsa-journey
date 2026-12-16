class Student:
    school="GIKI"
    
    @staticmethod
    def change_school(new_school):
        school = new_school
print("This is your new university: " ,Student.school)

    














class Addition:
    @staticmethod
    def add(a,b):
        return a+b 
print(Addition.add(5,6))