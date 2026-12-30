class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
            m x n 2D integer array matrix and an integer target

            each row in matrix sorted in non-dec order
            first integer of every row is > last integer of previous row

            true if target exists else false

            matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10
            2 dimensions
            ROWS and COLS
            how do we treat this as a flattened array
            3 rows 4 cols
            3 + 4 - 1
            12 cells
            3 * 4
            3 * 4 // 2 --> 6th cell so we do for mid 
            row = mid // cols
            6// 4 --> 1
            row = 1
            6 % 4 --> 2
            



        '''
        ROWS, COLS = len(matrix), len(matrix[0])
        l,r = 0, ROWS * COLS - 1
        while l <= r:
            mid = (l + r) // 2
            row = mid // COLS
            col = mid % COLS
            value = matrix[row][col]

            if value < target:
                l = mid + 1
            elif value > target:
                r = mid - 1
            else:
                return True
        return False




        