def isAnagram(s,t):
    if len(s) != len(t):
        return False

    count = {}
    for ch_s, ch_t in zip(s,t):
        count[ch_s] = count.get(ch_s, 0) + 1
        count[ch_t] = count.get(ch_t, 0) - 1
    return all(val ==0 for val in count.values())
