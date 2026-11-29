from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        @cache
        def dp(index, first_taken):
            if index >= len(nums):
                return 0
            if first_taken and index == len(nums) - 1:
                return 0
            return max(nums[index] + dp(index + 2, first_taken), dp(index + 1, first_taken))
        return max(dp(1, False), dp(0, True))