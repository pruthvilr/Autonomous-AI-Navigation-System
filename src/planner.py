import heapq

class AStarPlanner:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_path(self, start, goal, obstacles):
        open_list = []
        heapq.heappush(open_list, (0, start))
        came_from = {}
        g_score = {start: 0}
        
        while open_list:
            current = heapq.heappop(open_list)[1]
            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                return path[::-1]

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                neighbor = (current[0] + dx, current[1] + dy)
                if 0 <= neighbor[0] < self.width and 0 <= neighbor[1] < self.height:
                    if neighbor in obstacles: continue # The AI "sees" the wall
                    
                    temp_g = g_score[current] + 1
                    if neighbor not in g_score or temp_g < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = temp_g
                        # f = g (cost so far) + h (distance to goal)
                        f = temp_g + abs(goal[0]-neighbor[0]) + abs(goal[1]-neighbor[1])
                        heapq.heappush(open_list, (f, neighbor))
        return None