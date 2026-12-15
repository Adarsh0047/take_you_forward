n1 = int(input(f"Enter Number 1: "))
n2 = int(input(f"Enter Number 2: "))

if n1 == 1 and n2 == 1:
    print(f"The smallest common divisor is: {1}")
else:
    greater = max(n1, n2)
    for i in range(greater, (n1 * n2) + 1):
        if (i % n1 == 0) and (i % n2 == 0):
            lcm = i
            break

print(f"The smallest common divisor is: {lcm}")
