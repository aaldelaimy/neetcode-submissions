class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        INF = 2147483647

        ROWS, COLS = len(grid), len(grid[0])

        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c, 0))
        
        while q:

            for _ in range(len(q)):
                r, c, lvl = q.popleft()

                if grid[r][c] == INF:
                    grid[r][c] = lvl
                
                if r+1 < ROWS and grid[r+1][c] == INF:
                    grid[r+1][c] = lvl + 1
                    q.append((r+1, c, lvl +1))
                if r-1 >= 0 and grid[r-1][c] == INF:
                    grid[r-1][c] = lvl + 1
                    q.append((r-1,c, lvl +1))
                if c+1 < COLS and grid[r][c+1] == INF:
                    grid[r][c+1] = lvl + 1
                    q.append((r, c+1, lvl+1))
                if c-1 >= 0 and grid[r][c-1] == INF:
                    grid[r][c-1] = lvl + 1
                    q.append((r,c-1, lvl+1))
        
