class Solution:
    def solve(self, board: list[list[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if (r == 0 or r == rows - 1 or c == 0 or c == cols -1) and board[r][c] == "O":
                    queue.append((r,c))
                    board[r][c] = "S"
        while queue:
            i, j = queue.popleft()
            for x, y in [(-1,0), (1,0), (0,-1), (0,1)]:
                new_i = i + x
                new_j = j + y
                if 0 <= new_i < rows and 0 <= new_j < cols and board[new_i][new_j] == "O":
                    queue.append((new_i,new_j))
                    board[new_i][new_j] = "S"
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "S":
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    board[r][c] = "X"


        """
        Do not return anything, modify board in-place instead.
        """
        