# ──────────────────────────────────────────────────
# Problem  : 1961. Check If String Is a Prefix of Array
# Difficulty: Easy
# Tags     : Array, Two Pointers, String
# Link     : https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Runtime  : 2 ms (beats 3%)
# Memory   : 19116000 (beats 57%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=""
        for i in words:
            res+=i
            if res == s:
                ans=True
                break
            if len(res)>len(s):
                ans=False
        else:
            ans=False
        return ans