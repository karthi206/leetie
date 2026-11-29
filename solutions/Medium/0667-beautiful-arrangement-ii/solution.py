# ──────────────────────────────────────────────────
# Problem  : 667. Beautiful Arrangement II
# Difficulty: Medium
# Tags     : Array, Math
# Link     : https://leetcode.com/problems/beautiful-arrangement-ii/
# Runtime  : 0 ms (beats 100%)
# Memory   : 19928000 (beats 56%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def constructArray(self, n: int, k: int) -> List[int]:
        ans, a, z = [0] * n, 1, k + 1
        for i in range(k+1):
            if i % 2:
                ans[i] = z
                z -= 1
            else:
                ans[i] = a
                a += 1
        for i in range(k+1,n):
            ans[i] = i + 1
        return ans