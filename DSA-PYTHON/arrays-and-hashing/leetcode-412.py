def is_anagram(s, t):
    if len(s) != len(t):
        return False

    countS, countT = {}, {}

    for i in range(len(s)):
        countS[s[i]] = countS.get(s[i], 0) + 1
        countT[t[i]] = countT.get(t[i], 0) + 1

    return countS == countT


print(is_anagram("anagram", "nagaram"))   # True
print(is_anagram("rat", "car"))           # False
print(is_anagram("ab", "abc"))            # False