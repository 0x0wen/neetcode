class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, mid, right = 0, len(nums) // 2, len(nums) - 1
        while left <= mid and mid <= right:
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
                mid = (right - left) // 2 + left
            else:
                right = mid - 1
                mid = (right - left) // 2 + left
        return -1