n1 = int(input(f"Enter Number 1: "))
n2 = int(input(f"Enter Number 2: "))
common_divisor = 0
if n2 > n1:
    for i in range(1, n2):
        if i <= n1:
            if (n2 % i == 0) and (n1 % i == 0):
                common_divisor = i
else:
    for i in range(1, n1):
        if i <= n2:
            if (n2 % i == 0) and (n1 % i == 0):
                common_divisor = i

print(f"The greatest common divisor is: {common_divisor}")
