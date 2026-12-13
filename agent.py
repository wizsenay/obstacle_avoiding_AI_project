
# Direction constants
NORTH = 0
EAST = 1
SOUTH = 2
WEST = 3

# Movement changes for each direction
DIRECTIONS = {
    NORTH: (-1, 0),
    EAST: (0, 1),
    SOUTH: (1, 0),
    WEST: (0, -1)
}


class Agent:

    def __init__(self, row, col):

        self.row = row
        self.col = col

        # Initially facing North
        self.direction = NORTH

    def get_position(self):
        return self.row, self.col

    def turn_right(self):
        self.direction = (self.direction + 1) % 4

    def turn_left(self):
        self.direction = (self.direction - 1) % 4

    def turn_around(self):
        self.direction = (self.direction + 2) % 4

    def move_forward(self, rows, cols, obstacles):

        row_change, col_change = DIRECTIONS[self.direction]

        new_row = self.row + row_change
        new_col = self.col + col_change

        # Check boundaries
        if not (0 <= new_row < rows and 0 <= new_col < cols):
            return False

        # Check obstacles
        if (new_row, new_col) in obstacles:
            return False

        self.row = new_row
        self.col = new_col

        return True


def choose_action(agent, surroundings):

    # Get the direction the agent is facing
    direction = agent.direction

    # Map directions to their corresponding perception keys
    direction_names = {
        NORTH: "up",
        EAST: "right",
        SOUTH: "down",
        WEST: "left"
    }

    front = direction_names[direction]
    right = direction_names[(direction + 1) % 4]
    left = direction_names[(direction - 1) % 4]
    back = direction_names[(direction + 2) % 4]

    # Rule 1: Move forward if possible
    if not surroundings[front]:
        return "move"

    # Rule 2: Turn right if possible
    elif not surroundings[right]:
        return "right"

    # Rule 3: Turn left if possible
    elif not surroundings[left]:
        return "left"

    # Rule 4: Turn around if every other direction is blocked
    elif not surroundings[back]:
        return "around"
    else:
        return "stuck"
