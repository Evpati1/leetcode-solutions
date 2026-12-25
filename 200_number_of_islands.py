from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, colms = len(grid), len(grid[0])
        visited = set()

        def fneighbors(coords):
            d = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            x, y = coords
            neighbors = []
            for st1, st2 in d:
                nx = x + st1
                ny = y + st2
                if 0 <= nx <= rows - 1 and 0 <= ny <= colms - 1 and (nx, ny) not in visited and grid[nx][ny] == "1":
                    neighbors.append((nx, ny))
                    visited.add((nx, ny))
            return neighbors
                 
        islands = 0
        for i in range(rows):
            for j in range(colms):
                if grid[i][j] == "1" and (i, j) not in visited:
                    islands += 1
                    visited.add((i, j))  
                    cur_neighbors = fneighbors((i, j))
                    queue = deque(cur_neighbors)
                    while queue:
                        cur_item = queue.popleft()
                        cur_neighbors = fneighbors(cur_item)                     
                        queue += cur_neighbors                                 
        return islands