nums = [5, 2, 9, 1]

# Brute Force - First Sort and then Find the largest element at index -1. Time complexity is O(n log n)
num_sorted = sorted(nums)
largest = num_sorted[-1]

print(f"Largest element using brute force is: {largest}")



# Single Traversal Approach. Time complexity is O(n)
largest = nums[0]
for i in (nums):
    if i > largest:
        largest = i

print(f"Largest element using single traversal: {largest}")