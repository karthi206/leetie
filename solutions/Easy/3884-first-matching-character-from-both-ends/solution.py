# ──────────────────────────────────────────────────
# Problem  : 3884. First Matching Character From Both Ends
# Difficulty: Easy
# Tags     : Two Pointers, String
# Link     : https://leetcode.com/problems/first-matching-character-from-both-ends/
# Runtime  : 0 ms (beats 100%)
# Memory   : 19244000 (beats 25%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n // 2 + 1):
            if s[i] == s[n - i - 1]:
                return i
        return -1