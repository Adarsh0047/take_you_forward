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

high = 0
maximum = None
second_high = 0
sec_maximum = None
for k, v in frequency.items():
    if v > high:
        second_high = high
        sec_maximum = maximum
        high = v
        maximum = k
    elif v == high:
        if k < maximum:
            maximum = k
    elif v > second_high:
        second_high = v
        sec_maximum = k
    elif v == second_high:
        if k < sec_maximum:
            sec_maximum = k

if sec_maximum is None:
    sec_maximum = -1

print(f"Second maximum is {sec_maximum}")
