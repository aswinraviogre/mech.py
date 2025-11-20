lower = int(input("Enter lower limit: "))
upper = int(input("Enter upper limit: "))

print("Armstrong numbers between", lower, "and", upper, "are:")

for num in range(lower, upper + 1):
    order = len(str(num))       # number of digits
    total = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        total += digit ** order
        temp //= 10

    if total == num:
        print(num)
