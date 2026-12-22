nums = [4, 9, 2, 7, 5]
k = 7


def rotate(array):
    zero = array[0]
    rest = array[1:]
    rest.append(zero)
    return rest


if len(nums) == 1 or len(nums) == 0:
    print(f"Rotated Array: {nums}")
else:
    for i in range(k):
        nums = rotate(nums)
    print(f"Rotated Array: {nums}")
