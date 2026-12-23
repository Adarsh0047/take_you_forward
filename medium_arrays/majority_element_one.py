nums = [2, 1, 1]

threshold = len(nums) // 2
hash_map = {}

for n in nums:
    hash_map[n] = hash_map.get(n, 0) + 1
    if hash_map.get(n, 0) + 1 > threshold:
        break

print(f"The majority element is {n}")