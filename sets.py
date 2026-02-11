#sets-are unordered,unchangeable and do not allow duplicates
from tuples import courses

rooms={"chrome","firefox","opera","brave","moxilla"}
print(rooms)
print(type(rooms))
#len()
print(len(rooms))
#loop
for x in rooms:
    print(x)
#remove
rooms.remove("chrome")
print(rooms)
#loop
for x in rooms:
    print(x)
#dictionaries
#template