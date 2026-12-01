class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:

        result = set()

        for ch in set(s):

            left = s.find(ch)
            right = s.rfind(ch)

            if left < right:

                middle = set(s[left + 1:right])

                for char in middle:
                    result.add(ch + char + ch)

        return len(result)