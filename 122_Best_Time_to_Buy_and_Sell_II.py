class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        for i in range(len(prices)-1):
            cur_profit = prices[i + 1] - prices[i]
            if cur_profit > 0: 
                max_profit += cur_profit
            else:
                cur_profit = 0
        return max_profit