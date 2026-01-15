def max_specialty_patient(lst):
    spec = {
        "P": "Pediatrics",
        "O": "Orthopedics",
        "E": "ENT"
    }
    countP = countO = countE = 0
    for item in lst:
        if item == "P":
            countP += 1
        elif item == "O":
            countO += 1
        elif item == "E":
            countE += 1
    if countP > countO and countP > countE:
        return spec["P"]
    elif countO > countP and countO > countE:
        return spec["O"]
    else:
        return spec["E"]
print(max_specialty_patient([101, "P", 102, "O", 302, "P", 305, "P"]))
print(max_specialty_patient([101, "O", 102, "O", 302, "P", 305, "E", 401, "O", 656, "O"]))
print(max_specialty_patient([101, "P", 102, "E", 302, "P", 305, "P", 401, "E", 656, "O", 987, "E", "E", 601]))
