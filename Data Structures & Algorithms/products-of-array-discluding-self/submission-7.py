class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1 for n in nums]
        temp = 1
        for n in range(1, len(nums)):
            temp *= nums[n-1]
            res[n] *= temp
        temp = 1
        for n in range(len(nums) - 2, -1, -1):
            temp *= nums[n+1]
            res[n] *= temp
        return res