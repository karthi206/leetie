# ──────────────────────────────────────────────────
# Problem  : 609. Find Duplicate File in System
# Difficulty: Medium
# Tags     : Array, Hash Table, String
# Link     : https://leetcode.com/problems/find-duplicate-file-in-system/
# Runtime  : 29 ms (beats 84%)
# Memory   : 20208000 (beats 66%)
# Language : python
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import defaultdict
class Solution(object):
    def findDuplicate(self, paths):
        content_map=defaultdict(list)
        for path in paths:
            part=path.split()
            directory=part[0]
            for file_info in part[1:]:
                name,content=file_info.split('(')
                content=content[:-1]
                full_path=directory+"/"+name
                content_map[content].append(full_path)
        result=[]
        for file in content_map.values():
            if len(file)>1:
                result.append(file)
        return result 
        