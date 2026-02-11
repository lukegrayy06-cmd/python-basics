#list=used to store multiple elements in a single variable
#list is ordered,changeable and allows duplicates
students=["johari","michael","peter","mary","kate"]
mynums=[78,79,90,67,84]
print("student")
print("mynums")
print(type(mynums))
#len()-lenth
print(len(students))
print(len(mynums))
#aceesing list item
print(students[0])
print(students[3])
#modifying list item
print(students)
students[1]="Grayy"
print(students[1])
#list methods,append(),remove(),pop(),
#append-adds an item at the end
students.append("Grayy")
print(students)
#remove()-removes a specific item
students.remove("kate")
print(students)
#insert()-adds an element at a specific index
students.insert(1,"lewis")
print(students)
#looping through a list
for x in students:
    print(x)

