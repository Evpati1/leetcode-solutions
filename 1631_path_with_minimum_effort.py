from heapq import heappop, heappush
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        row, col = len(heights), len(heights[0])
        d = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        efforts = [[float('inf')] * col for i in range(row)]
        efforts[0][0] = 0
        queue = [(0, 0, 0)]
        visited = set()
        
        while queue:
            cost, r, c = heappop(queue)
            if (r == row - 1) and (c == col - 1): return cost
            for mw1, mw2 in d:
                nr, nc = r + mw1, c + mw2
                if 0 <= nr < row and 0 <= nc < col and (nr, nc) not in visited:
                    different = abs(heights[r][c] - heights[nr][nc])
                    new_effort = max(cost, different)
                    if efforts[nr][nc] > new_effort:
                        efforts[nr][nc] = new_effort
                        heappush(queue, (new_effort, nr, nc))
            visited.add((r, c))