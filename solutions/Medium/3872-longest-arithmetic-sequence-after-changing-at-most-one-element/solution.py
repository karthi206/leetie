# ──────────────────────────────────────────────────
# Problem  : 3872. Longest Arithmetic Sequence After Changing At Most One Element
# Difficulty: Medium
# Tags     : Array, Enumeration
# Link     : https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Runtime  : 1162 ms (beats 18%)
# Memory   : 38752000 (beats 24%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        left[1] = 2
        right[n - 2] = 2

        # Step 1: Calculate left arithmetic lengths
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # Step 2: Calculate right arithmetic lengths
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)

        # Step 3: Try replacing each element
        for i in range(n):

            # Extend left portion
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Extend right portion
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Connect both portions
            if 0 < i < n - 1:

                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 != 0:
                    continue

                d = diff // 2

                l = 1
                r = 1

                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r = right[i + 1]

                ans = max(ans, l + 1 + r)

        return ans