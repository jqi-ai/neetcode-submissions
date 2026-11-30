from functools import cache
from math import inf
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        coins = sorted(list(set(coins)))
        @cache
        def dp(amount_left: int):
            if amount_left == 0:
                return 0
            if amount_left < 0:
                return math.inf
            res = math.inf
            for c in coins:
                if c <= amount_left:
                    res = min(res, 1 + dp(amount_left - c))
            return res
        ans = dp(amount)
        return ans if ans != math.inf else -1