# ──────────────────────────────────────────────────
# Problem  : 3894. Traffic Signal Color
# Difficulty: Easy
# Tags     : Math, String, Simulation
# Link     : https://leetcode.com/problems/traffic-signal-color/
# Runtime  : 0 ms (beats 100%)
# Memory   : 19204000 (beats 17%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer and timer <=90:
            return "Red"
        else:
            return "Invalid"