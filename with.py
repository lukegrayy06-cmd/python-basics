with open("chrome.txt","w") as f:
    f.write("Hello User")
#read
with open("chrome.txt","r") as file:
    content=file.read()
    print(content)
