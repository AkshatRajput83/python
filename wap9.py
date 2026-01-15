def unique_list(lst):
    new_list = []
    for x in lst:
        if x not in new_list:
            new_list.append(x)
    return new_list
print(unique_list([1,2,3,3,3,3,4,5]))
