#dictionary-stores data in key:value pairs
student={
    "name":"Grayy",
    "age":18,
    "course":"python"
}
print(student)
print(type(student))
#accessing the values
print(student["name"])
print(student["age"])
print(student["course"])
#adding key:value
student["city"]="Nairobi"
print(student)
#update a value
student["course"]="cyber security"
print(student)
#accessing all keys.keys()
print(student.keys())
#values()
print(student.values())
#items()
print(student.items())
#loop through all the keys

#loop through all the values

#loop through all items
for x,y in student.items():
    print(x,":",y)