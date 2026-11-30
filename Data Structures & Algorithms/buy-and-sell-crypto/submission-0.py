class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        lowest = float('inf')
        for price in prices:
            if price < lowest:
                lowest = price
            else:
                res = max(res, price - lowest)
        return res
        