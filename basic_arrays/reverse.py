size = int(input("Enter the number of elements in the array: "))
array = []
for i in range(size):
    n = int(input(f"Enter the {i + 1} element: "))
    array.append(n)

reverse = []
for i in range(size - 1, -1, -1):
    reverse.append(array[i])
print(f"Reversed Array: {reverse}")
