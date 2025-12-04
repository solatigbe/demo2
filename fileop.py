userdetails = "admin is main user dummy text"
with open("demofile.txt",'r') as file:
    #data = file.read()
    data=file.readlines()
    print(data[0])
    #with open("demofile.txt",'w') as file:
    file.write(userdetails+"\n")
    file.write("hello world")


    FileNotFoundError():
    