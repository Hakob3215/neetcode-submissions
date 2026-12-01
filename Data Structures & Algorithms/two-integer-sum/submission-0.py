class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remain = {} # num to index
        for i in range(len(nums)):
            if remain.get(target - nums[i], None) != None:
                return [remain[target - nums[i]], i]
            else:
                remain[nums[i]] = i
        print(remain)
        return []