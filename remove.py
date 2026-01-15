t1 = [(4,5), (4,), (8,6,7), (1,), (3,4,6,7)]
k = 1
list1 = []
for ele in t1:
    length=len(ele)
    if length != k:
        list1.append(ele)

print(list1)
