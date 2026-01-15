list=[10,20,30]
try:
    index=int(input("Enter the Index:"))
    print(list[index])
except IndexError:
    print("Index out of range!")
