nums = [5, 2, 9, 1]
n = len(nums)

# Brute Force - Sort the array and then traverse from reverse to find the second largest element
nums_sorted = sorted(nums)
largest = nums_sorted[-1]
has_second_largest = False

for i in (n - 2, -1, -1):
    if nums_sorted[i] < largest:
        second_largest = nums_sorted[i]
        has_second_largest = True
        break

if has_second_largest:
    print(f"Second Largest using brute force: {second_largest}")


# Better Approach Use two passes to identify the second largest element
largest = nums[0]
for num in nums:
    if num > largest:
        largest = num

has_second_largest = False
for num in nums:
    if num < largest:
        if not has_second_largest or num > second_largest:
            second_largest = num
            has_second_largest = True

if has_second_largest:
    print(f"Second Largest using better approach: {second_largest}")


# Optimal Approach Track both largest and seccond largest in one pass
largest = nums[0]
second_largest = None
has_second_largest = False
for i in range(1, n):
    if nums[i] > largest:
        if not second_largest or largest > second_largest:
            second_largest = largest
            largest = nums[i]
            has_second_largest = True
        else:
            largest = nums[i]

if has_second_largest:
    print(f"Second Largest using optimal approach: {second_largest}")
