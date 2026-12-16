dic={
    "name" : "sufyan" ,
    "age" : 19 ,
    "roll_no" : 32
}

# print (dic)

print("=============== To accessing and playing CRUD on Dic ==================")

dic["name"]="sufyan khan" # exist key bvlaue chnage 
dic["makrs"]=565 # it is used to add new item in Dictionary
# print(dic)
# dic.update({"name" : "salman " , "age" : 34})
# dic.pop("name")
# dic.popitem() # it is used to remove the last item from the dictionary
# print(dic)
print("name" in dic)


print("============== to check the main some function/method in Dictionary ===============" )
dic2={
    "name" : "sufyan k",
    "age": 19,
    "cnic" : 1298173981

}



print("To print the keys of the Dic " , dic2.keys())
print("To print the value of Dic : "  , dic2.values())
print("To add both key:value we use : " , dic2.items())

new_dic=dic2.copy()
print("This is the copy of firts Dictionary " , new_dic)
















