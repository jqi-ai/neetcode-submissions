class Solution:
    def longestPalindrome(self, s: str) -> str:
        resLong, res = 0, 0
        def helper(left, right):
            nonlocal resLong, res
            while left > -1 and right < len(s):
                if s[left] == s[right]:
                    left -= 1
                    right += 1
                else:
                    pLong = right - left - 2
                    if pLong > resLong:
                        resLong = pLong
                        res = left + 1
                    break
        for i in range(len(s)):
            helper(i, i+1)
            helper(i-1, i+1)
        return s[res : res + resLong + 1]