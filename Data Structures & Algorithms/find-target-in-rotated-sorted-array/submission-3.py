class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while (left <= right):
            middle = (left + right) //2
            print(left, middle, right)
            if (nums[middle] == target):
                return middle
            if (nums[middle] > target):
                if nums[left] <= nums[middle]:
                    if nums[left] <= target:
                        right = middle - 1
                    else:
                        left = middle + 1
                else:
                    right = middle - 1
            else:
                if nums[right] >= nums[middle]:
                    if nums[right] >= target:
                        left = middle + 1
                    else:
                        right = middle - 1
                else:
                    left = middle + 1
        return -1

# have some middle. left and right. target
# if middle > target 
# (on the left IF left <= target)
# if middle < target
# (on the right IF right >= target)

# 7 8 3 4 5 6 