# ──────────────────────────────────────────────────
# Problem  : 1796. Second Largest Digit in a String
# Difficulty: Easy
# Tags     : Hash Table, String
# Link     : https://leetcode.com/problems/second-largest-digit-in-a-string/
# Runtime  : 3 ms (beats 61%)
# Memory   : 19288000 (beats 47%)
# Language : python3
# Copyright: (c) 2027 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def secondHighest(self, s: str) -> int:
        s1=[]
        for i in s:
            if i.isdigit():
                s1.append(int(i))
        s2=sorted(set(s1))
        if len(s2)<2:
            return -1
        return s2[-2]
