from heapq import heappop, heappush
class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        graph = {}
        visited = set()

        for i in range(len(edges)):
            p1, p2 = edges[i]
            graph.setdefault(p1, {})[p2] = succProb[i]
            graph.setdefault(p2, {})[p1] = succProb[i]
        

        probs = [0] * n
        probs[start_node] = 1

        queue = [(-1, start_node)]
        while queue:
            curprob, cur_point = heappop(queue)
            curprob = -curprob
            for i in graph.get(cur_point, {}):
                if probs[i] < graph[cur_point][i] * probs[cur_point] and i not in visited:
                   probs[i] = probs[cur_point] * graph[cur_point][i]
                   heappush(queue, (-probs[i], i))
            visited.add(cur_point)
            
        return probs[end_node]