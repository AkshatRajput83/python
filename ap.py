with open("welcome.txt", "w+") as f:
    f.write("Hello Akshat")
    f.seek(0)
    print(f.read())

    
