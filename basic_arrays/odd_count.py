size = int(input("Enter the number of elements in the array: "))
array = []
for i in range(size):
    n = int(input(f"Enter the {i + 1} element: "))
    array.append(n)

odd = 0
for i in array:
    if i % 2 != 0:
        odd += 1

print(f"Odd numbers count: {odd}")
