class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:    
        if len(cost) == 2: return min(cost[0], cost[1])
        dp = [0, 0, min(cost[0], cost[1])]
        for i in range(3, len(cost) + 1):          
            dp.append(min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2]))
        return dp[-1]