nums1 = [1, 1, 2, 3, 4]
nums2 = [2, 3, 5, 6]

n = len(nums1)
m = len(nums2)

i = 0
j = 0

unionset = []
while i < n and j < m:
    if nums1[i] < nums2[j]:
        current_value = nums1[i]
        i += 1
    elif nums2[j] < nums1[i]:
        current_value = nums2[j]
        j += 1
    else:
        current_value = nums1[i]
        i += 1
        j += 1

    if not unionset or unionset[-1] != current_value:
        unionset.append(current_value)

while i < n:
    current_value = nums1[i]
    if not unionset or unionset[-1] != current_value:
        unionset.append(current_value)
    i += 1

while j < m:
    current_value = nums2[j]
    if not unionset or unionset[-1] != current_value:
        unionset.append(current_value)
    j += 1

print(f"Union Set: {unionset}")
