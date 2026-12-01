class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointers?
        left = 0
        right = len(numbers) - 1
        while left != right:
            l = numbers[left]
            r = numbers[right]
            if l + r == target:
                return [left+1, right+1]
            if l + r < target:
                left += 1
            else:
                right -= 1
            
