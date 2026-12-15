s = "abcde"
goal = "abcde"


def rotate(string):
    first = string[0]
    remaining = string[1:]
    rotated = remaining + first
    return rotated


can_rotate = False
rot = s
for i in range(len(s)):
    rot = rotate(rot)
    if rot == goal:
        can_rotate = True
        break

print(f"Can be rotated? {can_rotate}")
