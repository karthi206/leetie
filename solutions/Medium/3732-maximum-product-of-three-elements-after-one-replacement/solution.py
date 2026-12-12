# ──────────────────────────────────────────────────
# Problem  : 3732. Maximum Product of Three Elements After One Replacement
# Difficulty: Medium
# Tags     : Array, Math, Greedy, Sorting
# Link     : https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Runtime  : 94 ms (beats 56%)
# Memory   : 31928000 (beats 38%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        k=100000
        nums.sort()
        max_pair=max(nums[0]*nums[1],nums[-1]*nums[-2])
        min_pair=nums[0]*nums[-1]
        original=max(nums[0]*nums[1]*nums[-1],
        nums[-3]*nums[-2]*nums[-1])
        return max(original,k*max_pair,-k*min_pair)