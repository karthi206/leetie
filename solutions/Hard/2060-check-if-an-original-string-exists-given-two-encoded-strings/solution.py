# ──────────────────────────────────────────────────
# Problem  : 2060. Check if an Original String Exists Given Two Encoded Strings
# Difficulty: Hard
# Tags     : String, Dynamic Programming
# Link     : https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
# Runtime  : 1232 ms (beats 7%)
# Memory   : 166808000 (beats 9%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, d: int) -> bool:
            if i == n and j == m:
                return d == 0

            def expand_a() -> bool:
                num = 0
                k = i
                while k < n and k < i + 3 and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, d + num):
                        return True
                    k += 1
                return False

            def expand_b() -> bool:
                num = 0
                k = j
                while k < m and k < j + 3 and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, d - num):
                        return True
                    k += 1
                return False

            if d == 0:
                if i < n and s1[i].isdigit():
                    return expand_a()
                if j < m and s2[j].isdigit():
                    return expand_b()
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False
            if d > 0:
                if j < m:
                    if s2[j].isdigit():
                        return expand_b()
                    return dfs(i, j + 1, d - 1)
                return False
            if i < n:
                if s1[i].isdigit():
                    return expand_a()
                return dfs(i + 1, j, d + 1)
            return False

        return dfs(0, 0, 0)