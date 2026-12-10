class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        totalProfit = 0
        for i in range(len(prices) - 1):
            currentProfit = prices[i+1] - prices[i]
            if currentProfit > 0:
                totalProfit += currentProfit
        return totalProfit