class SalaryNotInRangeError(Exception):
    pass
name = input("Enter the name: ")
salary = int(input("Enter salary: "))
try:
    if salary < 20000 or salary > 50000:
        raise SalaryNotInRangeError
    print("Salary is in range.")
except SalaryNotInRangeError:
    print(name, "salary not in range")
