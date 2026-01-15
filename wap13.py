d={}
while True:
    print("1-Add 2-Update 3-Delte 4-Exit")
    ch=int(input("Enter the choice:"))
    if ch==1:
        k=input("Key:");v=input("Value:")
        d[k]=v

    elif ch==2:
        k=input("Key to update:");v=input("Value:")
        d[k]=v
    elif ch==3:
        k=input("key to delete:")
        d.pop(k,None)
    else:
        break
    print(d)
        
