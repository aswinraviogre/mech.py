power_of_two = lambda n: 2 ** n

n = int(input("Enter how many powers of 2 you want: "))

for i in range(n):
    print(f"2^{i} =", power_of_two(i))
