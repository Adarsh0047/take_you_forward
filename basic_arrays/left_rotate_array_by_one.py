nums = [1, 2, 3, 4, 5]  # [2, 3, 4, 5, 1]
if len(nums) == 1 or len(nums) == 0:
    print(f"Rotated Array: {nums}")
else:
    nums_1 = nums[1:]
    zero = nums[0]
    nums_1.append(zero)
    nums = nums_1
    print(f"Rotated Array: {nums}")
