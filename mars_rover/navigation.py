from mars_rover.grid import BoundaryError, Grid, ObstacleError
from mars_rover.heading import turn_left, turn_right
from mars_rover.validation import validate_commands

MOVES = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}


class Rover:
    def __init__(self, x: int, y: int, heading: str, grid: Grid | None = None) -> None:
        self.x = x
        self.y = y
        self.heading = heading
        self.grid = grid

    def turn_left(self) -> None:
        self.heading = turn_left(self.heading)

    def turn_right(self) -> None:
        self.heading = turn_right(self.heading)

    def move_forward(self) -> bool:
        dx, dy = MOVES[self.heading]
        new_x, new_y = self.x + dx, self.y + dy
        if self.grid is not None:
            allowed, reason, message = self.grid.check_move(new_x, new_y)
            if not allowed:
                err_msg = message or reason or "Movement blocked"
                if reason == "Boundary violation":
                    raise BoundaryError(err_msg)
                raise ObstacleError(err_msg)
        self.x, self.y = new_x, new_y
        return True

    def execute(self, commands: str) -> None:
        validate_commands(commands)
        for command in commands:
            if command == "L":
                self.turn_left()
            elif command == "R":
                self.turn_right()
            elif command == "M":
                self.move_forward()
