size = int(input("Enter the number of elements in the array: "))
array = []
for i in range(size):
    n = int(input(f"Enter the {i + 1} element: "))
    array.append(n)

sum = 0
for i in array:
    sum += i

print(f"Sum: {sum}")
