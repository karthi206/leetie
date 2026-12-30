# ──────────────────────────────────────────────────
# Problem  : 2053. Kth Distinct String in an Array
# Difficulty: Easy
# Tags     : Array, Hash Table, String, Counting
# Link     : https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Runtime  : 2 ms (beats 73%)
# Memory   : 19568000 (beats 15%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        count=Counter(arr)
        for word in arr:
            if count[word] == 1:
                k-=1
                if k == 0:
                    return word
        return ""
        