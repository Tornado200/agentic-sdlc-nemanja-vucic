class BoundaryError(ValueError):
    """Raised when a target coordinate falls outside the grid bounds."""


class ObstacleError(ValueError):
    """Raised when a target coordinate is occupied by an obstacle."""


class Grid:
    def __init__(
        self,
        width: int,
        height: int,
        obstacles: set[tuple[int, int]] | None = None,
    ) -> None:
        self.width = width
        self.height = height
        self.obstacles: set[tuple[int, int]] = set(obstacles) if obstacles else set()

    def contains(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def check_move(self, x: int, y: int) -> tuple[bool, str | None, str | None]:
        if not self.contains(x, y):
            return (
                False,
                "Boundary violation",
                f"Position ({x}, {y}) outside grid bounds ({self.width}x{self.height})",
            )
        if (x, y) in self.obstacles:
            return (
                False,
                "Obstacle blocked",
                f"Movement blocked by obstacle at ({x}, {y})",
            )
        return True, None, None
