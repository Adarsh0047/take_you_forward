strings = ["lady", "lazy"]


subs = []
for inp in strings:
    for i in range(len(inp)):
        for j in range(i, len(inp) + 1):
            subs.append(inp[i:j])


freq = {}
for s in subs:
    if s not in freq:
        freq[s] = 1
    else:
        freq[s] += 1

l_st = ""
max_len = 0

for k, v in freq.items():
    if len(k) > max_len:
        if v == len(strings):
            max_len = len(k)
            l_st = k
print(f"Longest Substring is: {l_st}")
