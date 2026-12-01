from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s1 = defaultdict(int)
        t1 = defaultdict(int)
        for c in s:
            s1[c] += 1
        for c in t:
            t1[c] += 1
        for k in s1.keys():
            if s1[k] != t1[k]:
                return False
        return True
        