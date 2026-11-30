from string import ascii_uppercase
from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        mapping = {str(i+1) : ascii_uppercase[i] for i in range(26)}
        @cache
        def dp(index):
            if index >= len(s):
                return 1
            cur = s[index]
            bro = None
            if index + 1 < len(s):
                bro = s[index + 1]
            res = 0
            if cur in mapping:
                res += dp(index+1)
            if index + 1 < len(s) and f"{cur}{bro}" in mapping:
                res += dp(index+2)
            return res
        return dp(0)