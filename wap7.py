s = input("Enter a string: ")
n = s.find("not")
p = s.find("poor")
if n != -1 and p != -1 and n < p:
    s = s[:n] + "good" + s[p+4:]
print("Result:", s)
