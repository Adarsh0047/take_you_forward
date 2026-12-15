s = "bbccddaaa"


def get_frequency(string):
    freq = {}
    for ch in string:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq


freq = get_frequency(s)
sorted_freq = sorted(freq.items(), reverse=False)
# print(sorted_freq)
print([m[0] for m in sorted_freq])
