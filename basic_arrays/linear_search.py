nums = [4, 2, 7, 2]
target = 2

target_index = -1
for i in range(len(nums)):
    if nums[i] == target:
        target_index = i
        break

print(f"Found the target number {target} in index: {target_index}")
