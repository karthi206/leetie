# ──────────────────────────────────────────────────
# Problem  : 3545. Minimum Deletions for At Most K Distinct Characters
# Difficulty: Easy
# Tags     : Hash Table, String, Greedy, Sorting, Counting
# Link     : https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Runtime  : 3 ms (beats 36%)
# Memory   : 19144000 (beats 68%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        if len(freq)<=k:
            return 0
        delete=0
        frequency=sorted(freq.values())
        for i in range(len(frequency)-k):
            delete+=frequency[i]
        return delete