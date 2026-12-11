class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        ROWS, COLS = len(matrix), len(matrix[0])

        row = float('inf')
        for r in range(ROWS):
            
            if matrix[r][0] <= target <= matrix[r][COLS-1]:
                row = r
        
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