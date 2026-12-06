class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if (r == 0 or c == 0 or r == rows -1 or c == cols - 1) and grid[r][c] == 1:
                    queue.append((r,c))
                    grid[r][c] = 0
        while queue:
            i , j = queue.popleft()
            for x, y in [(1,0), (-1,0), (0,1), (0,-1)]:
                new_i = i + x
                new_j = j + y
                if 0 <= new_i < rows and 0 <= new_j < cols and grid[new_i][new_j] == 1:
                    grid[new_i][new_j] = 0
                    queue.append((new_i,new_j))
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    count += 1
        return count
                                 


        
       


         



        