nums = [0, 1, 0, 3, 12]
num_mod = []
zero_count = 0
for n in nums:
    if n != 0:
        num_mod.append(n)
    else:
        zero_count += 1

num_mod.extend([0] * zero_count)
nums = num_mod
print(nums)
