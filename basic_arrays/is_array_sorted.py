size = int(input("Enter the number of elements in the array: "))
array = []
for i in range(size):
    n = int(input(f"Enter the {i + 1} element: "))
    array.append(n)

curr = 0
sorting = True
for i in array:
    if i >= curr:
        curr = i
    else:
        sorting = False
        break

print(f"Is array sorted: {sorting}")
