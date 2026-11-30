class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        for n in range(len(nums)):
            if n != 0 and nums[n] == nums[n-1]:
                continue
            left = n + 1
            right = len(nums) - 1
            main = nums[n] * -1
            while left < right:
                total = nums[left] + nums[right]
                if total < main:
                    left += 1
                elif total > main:
                    right -= 1
                else:
                    res.add((nums[n], nums[left], nums[right]))
                    left += 1
                    right -= 1
        return [list(r) for r in res]

        