a = float(input("Enter Basic Salary: "))
if a <= 10000:
    hra = a * 20 / 100
    da = a * 80 / 100
elif a <= 20000:
    hra = a * 25 / 100
    da = a * 90 / 100
else:
    hra = a * 30 / 100
    da = a * 95 / 100
salary = a + hra + da
print("HRA =", hra)
print("DA  =", da)
print("Gross Salary =", salary)
