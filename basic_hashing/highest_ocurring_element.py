size = int(input("Enter the number of elements in the array: "))
array = []
for i in range(size):
    n = int(input(f"Enter the {i + 1} element: "))
    array.append(n)

frequency = {}
for element in array:
    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1

highest = 0
maximum = None
for k, v in frequency.items():
    if v > highest:
        highest = v
        maximum = k
    elif v == highest and k < maximum:
        maximum = k

print(f"Highest is: {maximum} with frequency: {highest}")
