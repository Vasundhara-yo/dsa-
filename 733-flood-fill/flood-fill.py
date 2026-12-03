
from collections import deque
class Solution:
    def floodFill(self, image, sr, sc, color):
        rows = len(image)
        cols = len(image[0])
        queue = deque()
        original = image[sr][sc]
        if original == color:
            return image
        queue.append((sr,sc))
        image[sr][sc] = color
        while queue:
            i, j = queue.popleft()
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                new_i = i + dx
                new_j = j + dy
                if new_i >= rows or new_i < 0 or new_j >= cols or new_j < 0:
                    continue
                if image[new_i][new_j] != original:
                    continue
                image[new_i][new_j] = color
                queue.append((new_i,new_j))
        return image
                
       