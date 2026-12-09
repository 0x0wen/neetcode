class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxprofit = 0
        while l < r and r < len(prices):
            if prices[l] > prices[r]:
                l = r
                r = l + 1
            else:
                maxprofit = max(maxprofit, prices[r] - prices[l])
                r += 1
        return maxprofit
