# ──────────────────────────────────────────────────
# Problem  : 1992. Find All Groups of Farmland
# Difficulty: Medium
# Tags     : Array, Depth-First Search, Breadth-First Search, Matrix
# Link     : https://leetcode.com/problems/find-all-groups-of-farmland/
# Runtime  : 55 ms (beats 75%)
# Memory   : 33148000 (beats 92%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m = len(land)
        n = len(land[0])
        result = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:
                    r2 = i
                    c2 = j

                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1

                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1

                    result.append([i, j, r2, c2])

                    for r in range(i, r2 + 1):
                        for c in range(j, c2 + 1):
                            land[r][c] = 0

        return result
