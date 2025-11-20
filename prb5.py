import cmath

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

d = cmath.sqrt(b*b - 4*a*c)

root1 = (-b + d) / (2*a)
root2 = (-b - d) / (2*a)

print("Root 1 =", root1)
print("Root 2 =", root2)
