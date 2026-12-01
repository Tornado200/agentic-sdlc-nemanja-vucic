import argparse
import sys

from mars_rover.grid import BoundaryError, Grid, ObstacleError
from mars_rover.navigation import Rover
from mars_rover.validation import InvalidCommandError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mars_rover")
    parser.add_argument("--commands", required=True)
    parser.add_argument("--position", required=True)
    parser.add_argument("--grid", required=True)
    args = parser.parse_args(argv)

    x, y, heading = args.position.split()
    width, height = args.grid.split()
    rover = Rover(int(x), int(y), heading, Grid(int(width), int(height)))
    try:
        rover.execute(args.commands)
    except InvalidCommandError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except (BoundaryError, ObstacleError) as error:
        print(f"Error: {error}", file=sys.stderr)
        print(
            f"Current position: {rover.x} {rover.y} {rover.heading}",
            file=sys.stderr,
        )
        return 1
    print(f"Final position: {rover.x} {rover.y} {rover.heading}")
    return 0
