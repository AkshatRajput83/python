d = {'a': 30, 'b': 10, 'c': 20}

sorted_dict = dict(sorted(d.items(), key=lambda x: x[1]))

print("Sorted Dictionary by Values:", sorted_dict)
