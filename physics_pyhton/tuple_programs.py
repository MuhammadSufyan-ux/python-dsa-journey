tuple=(13 , 32 , 19)
# tuple[0]="Salman"  tuple is not muteable so user can not . edit , update and delete the elements directly
# print(tuple)

# print(" The length of tuple is" , len(tuple))
print("The max value at tuple is : " , max(tuple))
print("The min vlaue at tuple is :" , min(tuple))
print("The sum of the tuple is : " , sum(tuple ))
print("The sorted tuple is : " , sorted(tuple) )



print("===================== Accessing section ==========================")


tuple2=["sufyan" , 8764 , 32 , 19 , 16201972772 , "swabi"]
# print(tuple2)
print(tuple2[0] ) #to access the index 0 elemment 
print(tuple2[1:4]) #Slicing mean to print the vlaue from specific idnex to index
print(tuple2[-1])
print(tuple2[-2])
print(tuple2.count(19))
print(tuple2.index(32))  #show the index of the elements in the list




print("================= when use the singl element in tuple ===================")
tuple3=(12,)   # if i mot the comma at the end it well assigned this as a integers
print(tuple3)



print("================= To check the memebership operato ron tuple =================")
tuple4=(12 , 34, 45)
print(12 in tuple4)
print(4 in tuple4 )





print("============== To us ethe loop to print the tuple ==============")
tuple5=(132 , 45, 67 , "sufyan " , "bsds" )
for elements in tuple5:
    print(elements)



print("================== The cancatenation and operator checking on tuple ======================")
tuple7=("sufyan" , 12 , 34 , 45 , 67)
tuple8=("sufyan" , 12 , 34 , 45 , 67)

print("the both tuple are equal : " , tuple7 is tuple8)
print("sufyan is presnet in tuple8 : " , "sufyan"  in tuple8)


sum =tuple7 + tuple8
print("The addition of tuple7 and tuple8 is : " , sum)


























