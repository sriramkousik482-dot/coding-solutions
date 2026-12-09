
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * (n+1)
        def frog(n):
            if n>=len(cost):
                return 0
            if dp[n]!=-1:
                return dp[n]
            left = cost[n] + frog(n+1)
            right = cost[n] + frog(n+2)
            dp[n] = min(left, right)
            return dp[n]
        return min(frog(0), frog(1))
