
import pygame
import sys
# from perception import perceive
from agent import Agent#, choose_action
from pathfinding import bfs

pygame.init()

# Window settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Obstacle-Avoiding Agent")

clock = pygame.time.Clock()

# Grid settings
CELL_SIZE = 40
ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE

# Colors (RGB)
BACKGROUND = (30, 30, 30)
GRID_COLOR = (80, 80, 80)
OBSTACLE_COLOR = (120, 120, 120)

# Obstacle positions (row, column)
obstacles = [
    (2, 3),
    (2, 4),
    (3, 4),
    (5, 7),
    (6, 7),
    (7, 7),
    (9, 10),
    (9, 11),
    (0, 5),
    (0, 3),
    (2, 2),
    (3, 1),
]

# Destination position (row, column)
goal_position = (10, 15)


def draw_goal():
    row, col = goal_position

    x = col * CELL_SIZE
    y = row * CELL_SIZE

    pygame.draw.rect(
        screen,
        GOAL_COLOR,
        (x + 4, y + 4, CELL_SIZE - 8, CELL_SIZE - 8)
    )


# Goal color
GOAL_COLOR = (40, 200, 80)

def draw_grid():
    # Draw vertical lines
    for col in range(COLS + 1):
        x = col * CELL_SIZE
        pygame.draw.line(
            screen, GRID_COLOR,
            (x, 0), (x, HEIGHT)
        )

    # Draw horizontal lines
    for row in range(ROWS + 1):
        y = row * CELL_SIZE
        pygame.draw.line(
            screen, GRID_COLOR,
            (0, y), (WIDTH, y)
        )


def draw_obstacles():
    for row, col in obstacles:
        x = col * CELL_SIZE
        y = row * CELL_SIZE

        pygame.draw.rect(
            screen,
            OBSTACLE_COLOR,
            (x, y, CELL_SIZE, CELL_SIZE)
        )

# Agent settings
# agent_position = [1, 1]  # [row, column]
agent = Agent(1, 1)
AGENT_COLOR = (40, 150, 255)


def draw_agent():
    row, col = agent.get_position() #agent_position

    x = col * CELL_SIZE
    y = row * CELL_SIZE

    # Draw the agent with a small margin
    pygame.draw.rect(
        screen,
        AGENT_COLOR,
        (x + 4, y + 4, CELL_SIZE - 8, CELL_SIZE - 8)
    )


#def move_agent(row_change, col_change):
#    current_row, current_col = agent_position

#    new_row = current_row + row_change
#    new_col = current_col + col_change

    # Check environment boundaries
#    if not (0 <= new_row < ROWS and 0 <= new_col < COLS):
#        return

    # Check whether the next cell contains an obstacle
#    if (new_row, new_col) in obstacles:
#        return

    # Update agent position
#    agent_position[0] = new_row
#    agent_position[1] = new_col


path = bfs(
    agent.get_position(),
    goal_position,
    ROWS,
    COLS,
    obstacles
)

PATH_COLOR = (220, 190, 40)

def draw_path():
    for row, col in path:

        x = col * CELL_SIZE
        y = row * CELL_SIZE

        pygame.draw.rect(
            screen,
            PATH_COLOR,
            (x + 12, y + 12, CELL_SIZE - 24, CELL_SIZE - 24)
        )


path_index = 0
print("path:", path)



def replan_path():

    global path, path_index

    # Calculate a new path from current position
    path = bfs(
        agent.get_position(),
        goal_position,
        ROWS,
        COLS,
        obstacles
    )

    # The new path starts at the agent's current position
    path_index = 1

    if path:
        print("New path calculated!")
        print(path)
    else:
        print("No available path to the destination!")


# Main application loop
running = True
MOVE_INTERVAL = 60
last_move_time = 0


while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            col = mouse_x // CELL_SIZE
            row = mouse_y // CELL_SIZE

            clicked_cell = (row, col)

            if clicked_cell not in obstacles and clicked_cell != goal_position:
                obstacles.append(clicked_cell)

        current_time = pygame.time.get_ticks()
    
    
    if current_time - last_move_time >= MOVE_INTERVAL:

        if agent.get_position() == goal_position:
            print("Destination reached!")

        elif path_index < len(path):

            next_position = path[path_index]

            # Check whether the next position is blocked
            if next_position in obstacles:

                print("Path blocked! Replanning...")
                replan_path()

            else:
                agent.row, agent.col = next_position
                path_index += 1

        else:
            print("No more positions in the path!")

    last_move_time = current_time



        # 1. Perceive the surroundings
        #surroundings = perceive(
        #    agent.get_position(),
        #    ROWS,
        #    COLS,
        #    obstacles
        #)

        # 2. Choose an action
        #action = choose_action(agent, surroundings)

        # 3. Execute the action
        #if action == "move":
        #    agent.move_forward(ROWS, COLS, obstacles)

        #elif action == "right":
        #    agent.turn_right()

        #elif action == "left":
        #    agent.turn_left()

        #elif action == "around":
        #    agent.turn_around()

        #elif action == "stuck":
        #    print("Agent is stuck!")

        #last_move_time = current_time

    
    #for event in pygame.event.get():

    #    if event.type == pygame.QUIT:
    #        running = False

        # Keyboard controls
    #    if event.type == pygame.KEYDOWN:

    #        if event.key == pygame.K_UP:
    #            agent.move_forward() #move_agent(-1, 0)

    #        elif event.key == pygame.K_DOWN:
    #            agent.move_forward()#move_agent(1, 0)

    #        elif event.key == pygame.K_LEFT:
    #            agent.move_forward()#move_agent(0, -1)

    #        elif event.key == pygame.K_RIGHT:
    #            agent.move_forward()#move_agent(0, 1)


    screen.fill(BACKGROUND)
    
    draw_obstacles()
    draw_grid()
    draw_path()
    draw_goal()
    draw_agent()

    #surroundings = perceive(
    #    agent.get_position(), #agent_position,
    #    ROWS,
    #    COLS,
    #    obstacles
    #)

    #print(surroundings)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
