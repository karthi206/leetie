# ──────────────────────────────────────────────────
# Problem  : 3545. Minimum Deletions for At Most K Distinct Characters
# Difficulty: Easy
# Tags     : Hash Table, String, Greedy, Sorting, Counting
# Link     : https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Runtime  : 2 ms (beats 69%)
# Memory   : 19228000 (beats 44%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for ch in s :
            freq[ch]=freq.get(ch,0)+1
        if len(freq) <= k:
            return 0
        frequency=sorted(freq.values())
        delete=0
        for i in range(len(frequency)-k):
            delete+=frequency[i]
        return delete