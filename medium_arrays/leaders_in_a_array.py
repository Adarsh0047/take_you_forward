nums = [10, 22, 12, 3, 0, 6]

n = len(nums)

suffix_max = [0] * n

suffix_max[n-1] = nums[n-1]

for i in range(n-2, -1, -1):
    suffix_max[i] = max(nums[i], suffix_max[i+1])

leaders = []

for i in range(n-1):
    if nums[i] > suffix_max[i+1]:
        leaders.append(nums[i])

leaders.append(nums[n-1])

print(f"Leaders: {leaders}")