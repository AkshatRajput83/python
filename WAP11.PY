t1 = [(4, 5), (4,), (8, 6, 7), (1,), (3, 4, 6, 7)]
k = int(input("Enter the length of tuple to delete: "))
result = []
for tup in t1:
    if len(tup) != k:
        result.append(tup)
print("Result:", result)
