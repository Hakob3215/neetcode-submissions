class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # run binary search on rows total:
        # idea choose middle row and take row[0] and row[-1]
        # if target >= row[0] and target <= row[-1]:
        #  run binary search on row
        left = 0
        right = len(matrix) -1 
        # left and right bounds
        while left <= right:
            middle = (right + left) // 2
            if target >= matrix[middle][0] and target <= matrix[middle][-1]:
                return search(matrix[middle], target)
            elif matrix[middle][0] < target:
                left = middle + 1
            else:
                right = middle - 1
        return False

# helper function for subrows
def search(nums: List[int], target: int) -> int:
    left = 0
    right = len(nums)-1
    while left <= right:
        middle = (right + left) // 2
        if nums[middle] == target:
            return True
        elif nums[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return False