n = int(input("Enter a Number: "))
n_comp = 2 * n - 1
for i in range(n_comp):
    if i < n:
        for j in range(i + 1):
            print("*", end = "")
        print()
for i in range(n_comp):
    if i >= n:
        for j in range(n_comp - i):
            print("*", end="")
        print()