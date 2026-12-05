class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        while l < r:
            total = target - numbers[l]
            if total == numbers[r]:
                return [l+1, r+1]
            elif total > numbers[r]:
                l += 1
            else:
                r -= 1
        return False