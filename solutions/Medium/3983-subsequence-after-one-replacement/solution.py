# ──────────────────────────────────────────────────
# Problem  : 3983. Subsequence After One Replacement
# Difficulty: Medium
# Tags     : Two Pointers, String
# Link     : https://leetcode.com/problems/subsequence-after-one-replacement/
# Runtime  : 0 ms (beats 0%)
# Memory   : 19160000 (beats 0%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m,n=len(s),len(t)
        i=j=k=0
        while i < m and j < n:
            c=t[j]
            if s[i] == c:
                i+=1
            j=max(i,j+1)
            if s[i] == c:
                i+=1
            j+=1
        return i == m
