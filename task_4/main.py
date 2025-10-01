import math

x = int(input("Введите число x: "))
y = int(input("Введите число y: "))
z = int(input("Введите число z: "))

h = x**(y + 1) + math.e**(y-1)/(1 + x * abs(y - math.tan(z))) * (1 + abs(y-x)) + (abs(y-x)**2 / 2) - (abs(y-x)**3/3)

print("h = ", h)