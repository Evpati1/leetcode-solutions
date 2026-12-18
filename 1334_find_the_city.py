from heapq import heappop, heappush
class Solution:   
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        def dijkstra(start_node):
            visited = set()
            count_of_neighbs = 0       
            queue = [(0, start_node)]
            while queue:
                cur_weight, cur_node = heappop(queue)
                if cur_node in visited: continue
                if cur_node != start_node and cur_node not in visited:
                    count_of_neighbs += 1
                for i in graph.get(cur_node, {}):
                    new_weight = cur_weight + graph[cur_node][i]
                    if new_weight <= distanceThreshold and i not in visited:
                        heappush(queue, (new_weight, i))
                visited.add(cur_node)
            return count_of_neighbs

        graph = {}
        neighbs = [0] * n     
        for nd1, nd2, distance in edges:
            graph.setdefault(nd1, {})[nd2] = distance
            graph.setdefault(nd2, {})[nd1] = distance
        
        min_val, min_num = float('inf'), 0
        for city in range(n):
            neighbs[city] += dijkstra(city)
            if neighbs[city] <= min_val:
                min_val = neighbs[city]
                min_num = city
        return min_num