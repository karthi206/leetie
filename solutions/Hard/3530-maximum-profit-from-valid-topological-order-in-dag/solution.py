# ──────────────────────────────────────────────────
# Problem  : 3530. Maximum Profit from Valid Topological Order in DAG
# Difficulty: Hard
# Tags     : Array, Dynamic Programming, Bit Manipulation, Graph Theory, Topological Sort, Bitmask
# Link     : https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
# Runtime  : 6837 ms (beats 17%)
# Memory   : 185976000 (beats 12%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def maxProfit(
        self, n: int, edges: List[List[int]], score: List[int]
    ) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        nodes = [(1 << v, pre[v], score[v]) for v in range(n)]
        f = [-1] * (1 << n)
        f[0] = 0
        for s, profit in enumerate(f):
            if profit == -1:
                continue
            pos = s.bit_count() + 1
            for bit, need, val in nodes:
                if s & bit or s & need != need:
                    continue
                t = s | bit
                candidate = profit + pos * val
                if candidate > f[t]:
                    f[t] = candidate
        return f[-1]