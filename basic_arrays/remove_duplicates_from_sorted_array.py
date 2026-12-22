nums = [1, 1, 2, 2, 3]

n  = len(nums)

unique_position = 1

for current in range(1, n):
    if nums[current] != nums[unique_position - 1]:
        nums[unique_position] = nums[current]
        unique_position += 1

print(f"K = {unique_position}, array: {nums}")