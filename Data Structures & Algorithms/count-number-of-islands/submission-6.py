class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])

        

        visit = set()
        def dfs(row, col):
            nonlocal visit

            if (
                (row, col) in visit or
                row >= ROWS or col >= COLS or
                row < 0 or col < 0 or
                grid[row][col] == '0'
            ):
                return
            
            visit.add((row, col))
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)
        
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visit:
                    dfs(r, c)
                    res += 1
        
        return res