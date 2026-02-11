#tuples are ordered,unchangeable and allows duplicates
courses=("HTML","CSS","PYTHON","JAVASCRIPT","BOOTSTRAP")
print(courses)
print(type(courses))
#accessing the item
print(courses[1])
#len
print(len(courses))
#loop
for course in courses:
    print(course)
    print(type(course))
#tuple()
digits=tuple((19,4,34,90,67,45))
print(digits)
print(type(digits))
