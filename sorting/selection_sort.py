array = [2, 1, 4, 3, 5]

n = len(array)

for i in range(
    n - 1
):  # Outer loop decides which position to fill; The reason we have n-1 here is as we sort automatically the last element becomes the largest. So last iteration not required
    min_index = i
    for j in range(i + 1, n):  # Inner loop does the searching in the unsorted array
        if array[j] < array[min_index]:
            min_index = j
    if min_index != i:
        array[i], array[min_index] = array[min_index], array[i]

print(f"Sorted Array: {array}")
