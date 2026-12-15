s = "aab"
t = "abb"


def get_freq(string):
    freq = {}
    for ch in string:
        if ch not in freq:
            freq[ch] = 1
        else:
            freq[ch] += 1
    return freq


if len(s) != len(t):
    print(f"Not anagram")

else:
    freq_s = get_freq(s)
    freq_t = get_freq(t)

    if freq_s == freq_t:
        print("Anagram")
    else:
        print("Not anagram")
