class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check each row
        nums = []
        for row in board:
            nums = []
            for c in row:
                if c.isdigit():
                    nums.append(c)
            if len(nums) != len(set(nums)):
                return False
        for i in range(9):
            nums = []
            col = [row[i] for row in board]
            for c in col:
                if c.isdigit():
                    nums.append(c)
            if len(nums) != len(set(nums)):
                return False
        for (i, j) in [(0,0), (0,3), (0,6), (3, 0), (3, 3), (3, 6), (6, 0), (6, 3), (6, 6)]:
            nums = []
            res = get_grid(board, i, j)
            for c in res:
                if c.isdigit():
                    nums.append(c)
                if len(nums) != len(set(nums)):
                    return False
        return True
        
def get_grid(grid, i, j):
    # traverse the 3x3 grid starting from coords i,j
    res = []
    for k in range(i,i+3):
        for l in range(j, j+3):
            res.append(grid[k][l])
    return res