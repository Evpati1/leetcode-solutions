from collections import deque
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:       
        graph = {}
        c_rooms = set()
        for num, i in enumerate(range(len(rooms))):
            graph[num] = rooms[i]
            c_rooms.add(num)

        queue = deque(graph[0])
        visited = {0}
        while queue:
            cur_key = queue.popleft()
            if cur_key in c_rooms and cur_key not in visited :
                queue += graph[cur_key]    
            visited.add(cur_key)
        if c_rooms == visited:
            return True
        return False