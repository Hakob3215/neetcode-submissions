class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_seen = {}
        for num in nums:
            if num_seen.get(num, False):
                return True
            else:
                num_seen[num] = True
        return False