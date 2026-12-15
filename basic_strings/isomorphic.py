str1 = "paper"
str2 = "title"
map = {}
for i, j in zip(str1, str2):
    if i not in map.keys():
        map[i] = j
    else:
        if map[i] != j:
            iso = False
            break
    iso = True

print(f"Isomorphic: {iso}")
