# ──────────────────────────────────────────────────
# Problem  : 2262. Total Appeal of A String
# Difficulty: Hard
# Tags     : Hash Table, String, Dynamic Programming
# Link     : https://leetcode.com/problems/total-appeal-of-a-string/
# Runtime  : 93 ms (beats 37%)
# Memory   : 19800000 (beats 65%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        current = 0
        total = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            current += i - last[idx]
            last[idx] = i

            total += current

        return total