# ──────────────────────────────────────────────────
# Problem  : 3500. Minimum Cost to Divide Array Into Subarrays
# Difficulty: Hard
# Tags     : Array, Dynamic Programming, Prefix Sum, Li Chao Tree
# Link     : https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Runtime  : 1219 ms (beats 49%)
# Memory   : 19476000 (beats 60%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        dp = [0] + [float("inf")] * n

        for l in range(n):
            base = dp[l] + k * (C[n] - C[l])
            for r in range(l + 1, n + 1):
                candidate = base + P[r] * (C[r] - C[l])
                if candidate < dp[r]:
                    dp[r] = candidate

        return dp[n]