fname=input("Enter the file name:")
with open(fname,"r") as f:
    words=f.read().split()
print("Word count:",len(words))
