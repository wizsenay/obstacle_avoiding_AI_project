
def is_blocked(row, col, rows, cols, obstacles):

    # Check environment boundaries
    if row < 0 or row >= rows:
        return True

    if col < 0 or col >= cols:
        return True

    # Check obstacles
    if (row, col) in obstacles:
        return True

    return False


def perceive(position, rows, cols, obstacles):

    row, col = position

    surroundings = {
        "up": is_blocked(row - 1, col, rows, cols, obstacles),
        "down": is_blocked(row + 1, col, rows, cols, obstacles),
        "left": is_blocked(row, col - 1, rows, cols, obstacles),
        "right": is_blocked(row, col + 1, rows, cols, obstacles)
    }

    return surroundings
