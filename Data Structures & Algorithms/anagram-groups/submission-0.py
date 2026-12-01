from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s_to_list = defaultdict(list)
        for s in strs:
            s_to_list[tuple(sorted(s))].append(s)
        return list(s_to_list.values())
