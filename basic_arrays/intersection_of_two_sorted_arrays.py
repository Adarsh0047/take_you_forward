nums1 = [1, 2, 2, 3, 4]
nums2 = [2, 2, 4, 5]

n = len(nums1)
m = len(nums2)

intersection = []

i = 0
j = 0

while i < n and j < m:
    if nums1[i] < nums2[j]:
        i += 1
    elif nums2[j] < nums1[i]:
        j += 1
    else:
        if not intersection or intersection[-1] != nums1[i]:
            intersection.append(nums1[i])
        i += 1
        j += 1

print(f"Intersection Set: {intersection}")
