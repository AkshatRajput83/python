from datetime import date

today = date.today()
print(today)
print(type(today))

# Correct way to convert date to ISO string
s = today.isoformat()
print("String representation:", s)
print(type(s))

