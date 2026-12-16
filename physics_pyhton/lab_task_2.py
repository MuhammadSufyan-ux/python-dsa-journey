
# Task number 1 is given below:


course_1=("CS101" , "Intro to programming " , 3)
course_2=("MATH201","Linear Algebra " , 4 )
course_3=("PHY102" , "Electromagentism" , 3)
catalog=[course_1, course_2 , course_3]
print("The title of second course is " , catalog[1][1])
print("The credit hours of second course is " , catalog[1][2])






# Task number 2 is given below:
enrolled_students=["ali" , "Sara" , "Bilal" , "Zara " , "Usman"]
enrolled_students.append("Ayesha")
enrolled_students.remove("Bilal")
enrolled_students.insert(1,"Hamza")
enrolled_students.sort()
print("Students" , enrolled_students)
print("length of students" , len(enrolled_students))








# Task number 3 are given below:

gradebook={
    "Ali" : [12, 34, 45],
    "Ayesha" :[12, 34, 45],
    "Hamza":[12, 45, 67],
    "sara":[34, 56, 78]

}


gradebook["Ali"][1]=50
gradebook["sufyan"]=[23, 45, 67]
print("The update and added students is given below \n ", gradebook)




















