# ──────────────────────────────────────────────────
# Problem  : 3983. Subsequence After One Replacement
# Difficulty: Medium
# Tags     : Two Pointers, String
# Link     : https://leetcode.com/problems/subsequence-after-one-replacement/
# Runtime  : 195 ms (beats 79%)
# Memory   : 19816000 (beats 98%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        i0 = i1 = j = 0

        while i1 < m and j < n:
            c = t[j]

            if s[i1] == c:
                i1 += 1

            i1 = max(i1, i0 + 1)

            if s[i0] == c:
                i0 += 1

            j += 1

        return i1 == m