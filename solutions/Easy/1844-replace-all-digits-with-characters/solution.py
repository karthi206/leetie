# ──────────────────────────────────────────────────
# Problem  : 1844. Replace All Digits with Characters
# Difficulty: Easy
# Tags     : String
# Link     : https://leetcode.com/problems/replace-all-digits-with-characters/
# Runtime  : 0 ms (beats 100%)
# Memory   : 19340000 (beats 6%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def replaceDigits(self, s: str) -> str:
        res=""
        for i in range(len(s)):
            if s[i].isdigit():
                shifted=chr(ord(s[i-1])+int(s[i]))
                res+=shifted
            else:
                res+=s[i]
        return res