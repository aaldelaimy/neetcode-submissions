class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        ROWS, COLS = len(matrix), len(matrix[0])

        row = float('inf')
        top, bottom = 0, ROWS - 1

        while top <= bottom:
            m = (top + bottom) // 2

            if target > matrix[m][COLS - 1]:
                top = m + 1
            elif target < matrix[m][0]:
                bottom = m - 1
            else:
                row = m
                break
        
        if row == float('inf'):
            return False
        
        l, r = 0, COLS - 1

        while l <= r:
            m = (r + l) // 2

            if matrix[row][m] < target:
                l = m + 1
            elif matrix[row][m] > target:
                r = m - 1
            else:
                return True
        
        return False