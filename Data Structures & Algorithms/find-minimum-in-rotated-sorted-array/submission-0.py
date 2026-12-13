class Solution:
    def findMin(self, nums: List[int]) -> int:
        # take array
        # split down middle:
        # where the split / min is depends on the bounds of the List
        # if LEFT > middle => answer is in left half
        left = 0
        right = len(nums) - 1
        mini = float(math.inf)
        while left <= right:
            middle = (left + right) // 2
            if nums[right] > nums[middle]:
                mini = min(mini, nums[middle])
                right = middle
            else:
                mini = min(mini, nums[right])
                left = middle + 1
        return mini