class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxi = 0
        if len(prices) <= 1:
            return maxi
        
        min_price = float(math.inf)

        for p in prices:
            min_price = min(min_price, p)
            maxi = max(maxi, p - min_price)
        return maxi
            