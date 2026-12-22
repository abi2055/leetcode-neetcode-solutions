class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        
        num_islands = 0
        visited = set()

        def dfs(r, c):
            dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]

            for rd, rc in dirs:
                if (0 <= (r + rd) < ROWS and 0 <= (c + rc) < COLS and grid[rd + r][rc + c] != "0" and (r + rd, c + rc) not in visited):
                    visited.add((rd + r, rc + c))
                    dfs(r + rd, c + rc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    visited.add((r,c))
                    dfs(r,c)
                    num_islands += 1
        
        return num_islands
