class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def check(k, h, piles):
            counter = sum((p + k - 1) // k for p in piles)
            return counter <= h
        
        l, r = 1, max(piles)
        ans = r
        while l <= r:
            m = l + (r - l) // 2
            if check(m, h, piles):
                ans = m
                r = m - 1
            else:
                l = m + 1
        return ans