from collections import deque
from typing import List

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows = len(mat)
        cols = len(mat[0])
        queue = deque()
        for r in range(rows):
            for c in range(cols):

                if mat[r][c] == 0:
                    queue.append((r,c))
                else:
                    mat[r][c] = -1
        while queue:
            i, j = queue.popleft()
            for x, y in [(-1,0),(1,0),(0,-1),(0,1)]:
                new_i = i + x
                new_j = j + y
                if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols:
                    continue
                if mat[new_i][new_j] == -1:
                    mat[new_i][new_j] = mat[i][j] + 1
                    queue.append((new_i,new_j))
        return mat
        

