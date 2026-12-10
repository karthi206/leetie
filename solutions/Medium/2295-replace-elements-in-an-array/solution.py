# ──────────────────────────────────────────────────
# Problem  : 2295. Replace Elements in an Array
# Difficulty: Medium
# Tags     : Array, Hash Table, Simulation
# Link     : https://leetcode.com/problems/replace-elements-in-an-array/
# Runtime  : 88 ms (beats 38%)
# Memory   : 50472000 (beats 81%)
# Language : python
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def arrayChange(self, nums, operations):
        pos={}
        for index,val in enumerate(nums):
            pos[val]=index
        for old,new in operations:
            index=pos[old]
            nums[index] = new
            del pos[old]
            pos[new]=index
        return nums
        