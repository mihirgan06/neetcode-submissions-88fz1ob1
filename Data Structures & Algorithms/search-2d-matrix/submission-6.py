class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
            Given: m x n 2d integer array matrix and an integer target

            each row in matrix is sorted in nondec order

            first integer of every row is > last integer of the prev row


            we need to treat the grid as if its flattening without actually flattening it


            matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10



            ROWS is len(grid), COLS = len(grid[0])

        '''
        ROWS = len(matrix)
        COLS = len(matrix[0])
        l,r = 0, ROWS * COLS - 1
        while l <= r:
            mid = (l + r) // 2
            row = mid // COLS
            col = mid % COLS
            value = matrix[row][col]

            if value == target:
                return True
            elif value < target:
                l = mid + 1
            elif value > target:
                r = mid - 1
        return False

