# ──────────────────────────────────────────────────
# Problem  : 2104. Sum of Subarray Ranges
# Difficulty: Medium
# Tags     : Array, Stack, Monotonic Stack
# Link     : https://leetcode.com/problems/sum-of-subarray-ranges/
# Runtime  : 2336 ms (beats 10%)
# Memory   : 12216000 (beats 75%)
# Language : python
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def subArrayRanges(self, nums):
        total=0
        for i in range(len(nums)):
            maxi=nums[i]
            mini=nums[i]
            for j in range(i,len(nums)):
                mini=min(mini,nums[j])
                maxi=max(maxi,nums[j])
                total+=maxi-mini
        return total
        