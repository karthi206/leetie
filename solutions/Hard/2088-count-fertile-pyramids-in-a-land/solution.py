# ──────────────────────────────────────────────────
# Problem  : 2088. Count Fertile Pyramids in a Land
# Difficulty: Hard
# Tags     : Array, Dynamic Programming, Matrix
# Link     : https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Runtime  : 201 ms (beats 50%)
# Memory   : 23792000 (beats 21%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        count=0
        dp=[row[:] for row in grid]
        for i in range(m-2,-1,-1):
            for j in range(1,n-1):
                if grid[i][j] == 1:
                    dp[i][j]=1+min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])
                    count+=dp[i][j]-1
        dp=[row[:] for row in grid]
        for i in range(1,m):
            for j in range(1,n-1):
                if grid[i][j] == 1:
                    dp[i][j]=1+min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])
                    count+=dp[i][j]-1
        return count