# with open("myfile.txt", "w") as file:
#     file.write("Name: Sufyan\n")
#     file.write("Course: Data Science\n")
#     file.write("Semester: 1")

# print("File created successfully!")




# with open("myfile.txt" , "r") as file:
#     content=file.read()
# print(content)





# with open("myfile.txt" , "a") as file:
#     file.write("\nThis is new data added in existing file without deleting the existing data")
#     file.close()






# this is writing function used to write the data in file and it create the file for first time 
with open("newfile.txt" , "w") as content :
    content.write("\nThis is my practice file and create it and wrote the data in this file so enjoy it !!!!!!!!!!......")
    content.close()




# For the reading the file from current created we need to initialized the content.read()
with open("newfile.txt" , "r") as content:
    file = content.read()
print(file)    



# This is Append function in file handling for adding new text in the currnet file
with open("newfile.txt" , "a")  as content:
    content.write("\nThis is append function used to add the new text in currnet file!!!!!!!!!1.......")
    content.close()