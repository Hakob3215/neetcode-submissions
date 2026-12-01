from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        return [x[0] for x in sorted(list(counts.items()), key=lambda y: y[1], reverse=True)][:k]
