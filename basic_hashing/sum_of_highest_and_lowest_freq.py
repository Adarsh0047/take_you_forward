size = int(input("Enter the number of elements in the array: "))
array = []
for i in range(size):
    n = int(input(f"Enter the {i+1} element: "))
    array.append(n)

frequency = {}
for element in array:
    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1

highest = 0
maximum = None
lowest = float("inf")
minimum = None
print(frequency)
for k, v in frequency.items():
    if v > highest:
       highest = v
       maximum = k
    if v < lowest:
        lowest = v
        minimum = k
       

print(f"Sum of highest and lowest is {highest + lowest}")