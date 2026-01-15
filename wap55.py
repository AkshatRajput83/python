f1 = open("lovekush.txt", "r")
f1.seek(0)
data = f1.read()
f2 = open("destination.txt", "w")
f2.write(data)
f1.close()
f2.close()

print("File copied successfully!")
