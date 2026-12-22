nums = [3, 0, 1]

bool_array = [False] * (len(nums) + 1)
for i in nums:
    bool_array[i] = True

for idx, i in enumerate(bool_array):
    if i == False:
        break

print(f"The number not present is: {idx}")
