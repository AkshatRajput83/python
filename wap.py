def is_perfect(num):
    sum = 0

    for i in range(1, num):
        if num % i == 0: 
            sum += i

    if sum == num:
        return True
    else:
        return False
n = int(input("Enter a number: "))

if is_perfect(n):
    print(n, "is a Perfect Number")
else:
    print(n, "is NOT a Perfect Number")
