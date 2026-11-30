with open("notes.txt","r+") as file:
    
    content1 =file.readline()    # Read one line
    print(content1) 

    content2 =file.readlines()   # Read all lines into a list
    print(content2) 

    content3 = file.read()       # Read remaining content
    print(content3)


