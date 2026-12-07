import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r
        while l <= r:
            m = l + (r - l) // 2
            totalTime = sum(math.ceil(p / m) for p in piles)
            if totalTime <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res