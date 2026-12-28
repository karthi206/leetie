# ──────────────────────────────────────────────────
# Problem  : 3964. Minimum Lights to Illuminate a Road
# Difficulty: Medium
# Tags     : Array, Prefix Sum
# Link     : https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Runtime  : 285 ms (beats 47%)
# Memory   : 31268000 (beats 68%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n

        # Record existing illumination ranges.
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = i + lights[i] + 1

                diff[left] += 1

                if right < n:
                    diff[right] -= 1

        # Calculate coverage using prefix sums.
        coverage = [0] * n
        coverage[0] = diff[0]

        for i in range(1, n):
            coverage[i] = coverage[i - 1] + diff[i]

        ans = 0
        i = 0

        # Greedily illuminate uncovered positions.
        while i < n:
            if coverage[i] == 0:
                ans += 1
                i += 3
            else:
                i += 1

        return ans