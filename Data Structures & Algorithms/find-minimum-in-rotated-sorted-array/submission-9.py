class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            m = l + (r - l) // 2
            if nums[l] <= nums[m]:
                if nums[m] < nums[r]:
                    return nums[l]
                elif m == r - 1 or m == l:
                    return nums[r]
                else:
                    l = m
            else:
                if l == m - 1  or m == l:
                    return nums[m]
                else:
                    r = m
            