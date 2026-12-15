inp = input("Enter a string: ").lower()

subs = []
for i in range(len(inp)):
    for j in range(i, len(inp) + 1):
        subs.append(inp[i:j])

lar_len = 0

print(subs)
for sub in subs:
    sub = sub.lstrip("0")
    length = len(sub)
    if length > lar_len:
        lar_len = length
        if int(sub) % 2 != 0:
            odd_string = sub

print(odd_string)
