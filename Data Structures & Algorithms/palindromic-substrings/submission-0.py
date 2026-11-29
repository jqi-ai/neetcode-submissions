class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        def helper(left, right):
            nonlocal res
            while left > -1 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            res += math.ceil(float(right - left - 1) / 2) 
        for i in range(len(s)):
            helper(i, i)
            helper(i, i+1)
        return res