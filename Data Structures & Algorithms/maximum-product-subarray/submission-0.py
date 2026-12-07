class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curMin, curMax = 1, 1

        for num in nums:
            tmpMax = curMax * num
            tmpMin = curMin * num
            curMax = max(tmpMax, tmpMin, num)
            curMin = min(tmpMax, tmpMin, num)
            res = max(res, curMax)
        return res