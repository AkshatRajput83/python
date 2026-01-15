basic = float(input("Enter Basic Salary: "))
if basic <= 10000:
    hra = basic * 0.20
    da = basic * 0.80

elif basic <= 20000:
    hra = basic * 0.25
    da = basic * 0.90

else:
    hra = basic * 0.30
    da = basic * 0.95
gross_salary = basic + hra + da
print("Basic Salary:", basic)
print("HRA:", hra)
print("DA:", da)
print("Gross Salary:", gross_salary)
