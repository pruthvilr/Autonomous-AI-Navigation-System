import pygame
import sys
import random
from src.planner import AStarPlanner

# Configuration
GRID_SIZE = 20
CELL_SIZE = 30
WINDOW_SIZE = GRID_SIZE * CELL_SIZE

# Colors
COLOR_BG = (240, 240, 240)
COLOR_WALL = (44, 62, 80)
COLOR_START = (46, 204, 113)
COLOR_GOAL = (231, 76, 60)
COLOR_PATH = (52, 152, 219)
COLOR_ROBOT = (241, 196, 15)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("AI Autonomous Navigation Simulator")
    clock = pygame.time.Clock()

    # Define Start and Goal
    start, goal = (1, 1), (18, 18)
    
    # Generate Random Obstacles
    obstacles = set()
    for _ in range(60):  # Increased to 60 for a better challenge
        obs = (random.randint(0, GRID_SIZE-1), random.randint(0, GRID_SIZE-1))
        # Ensure obstacles don't spawn on start or goal
        if obs != start and obs != goal:
            obstacles.add(obs)

    # Initialize the AI Planner (A* Algorithm)
    planner = AStarPlanner(GRID_SIZE, GRID_SIZE)
    path = planner.get_path(start, goal, obstacles)
    
    # Check if a path was found; if not, retry once or just show the map
    if not path:
        print("⚠️ No clear path found! Try running again for a new map.")

    step = 0
    while True:
        screen.fill(COLOR_BG)
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Draw Obstacles (Walls)
        for obs in obstacles:
            pygame.draw.rect(screen, COLOR_WALL, (obs[0]*CELL_SIZE, obs[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        # Draw the Goal
        pygame.draw.rect(screen, COLOR_GOAL, (goal[0]*CELL_SIZE, goal[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        # Draw the Start point
        pygame.draw.rect(screen, COLOR_START, (start[0]*CELL_SIZE, start[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        # Navigation Movement Logic
        if path and step < len(path):
            robot_pos = path[step]
            step += 1
        else:
            robot_pos = goal if path else start
        
        # Draw the full Path (so we can see what the AI planned)
        if path:
            for p in path:
                pygame.draw.rect(screen, COLOR_PATH, 
                                 (p[0]*CELL_SIZE + CELL_SIZE//3, 
                                  p[1]*CELL_SIZE + CELL_SIZE//3, 
                                  CELL_SIZE//3, CELL_SIZE//3))

        # Draw the Robot (Yellow Circle)
        pygame.draw.circle(screen, COLOR_ROBOT, 
                           (robot_pos[0]*CELL_SIZE + CELL_SIZE//2, 
                            robot_pos[1]*CELL_SIZE + CELL_SIZE//2), 
                           CELL_SIZE//3)

        pygame.display.flip()
        clock.tick(10) # Speed of the simulation (10 steps per second)

if __name__ == "__main__":
    main()