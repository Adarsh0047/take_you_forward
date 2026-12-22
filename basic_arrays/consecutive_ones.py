nums = [1, 1, 0, 1, 1, 1]

num_strs = []
n_str = ""
for n in nums:
    if n == 1:
        n_str += str(n)
    elif n_str != "":
        num_strs.append(n_str)
        n_str = ""
    else:
        pass
    if n_str:
        num_strs.append(n_str)

max_len = max([len(x) for x in num_strs])
print(f"Maximum Length: {max_len}")
