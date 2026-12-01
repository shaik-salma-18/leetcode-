from collections import Counter

class Solution:
    def canConstruct(self, ransomNote, magazine):
        a = Counter(magazine)
        b = Counter(ransomNote)

        return all(a[ch] >= count for ch, count in b.items())