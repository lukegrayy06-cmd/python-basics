#open(filename,mode)
#modes-read,w-write,a-append,x-create
#write
x=open("demo.txt","w")
x.write("Hello World")
x.close()
#append
y=open("demo.txt","a")
y.write("This is a test program")
y.close()
#read
z=open("demo.txt","r")
print(z.read())
z.close()
#x-create
file=open("demo.txt","w")
file.write("Hello World")
file.write("this is a test program")
file.close()
