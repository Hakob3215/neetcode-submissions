class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        maxi = 0
        for num in nums:
            count = 0
            if (num - 1) in s:
                continue
            j = num
            while j in s:
                count += 1
                j += 1
            maxi = max(maxi, count)

        return maxi