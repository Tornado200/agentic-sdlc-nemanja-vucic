import argparse

from mars_rover.grid import Grid
from mars_rover.navigation import Rover


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mars_rover")
    parser.add_argument("--commands", required=True)
    parser.add_argument("--position", required=True)
    parser.add_argument("--grid", required=True)
    args = parser.parse_args(argv)

    x, y, heading = args.position.split()
    width, height = args.grid.split()
    rover = Rover(int(x), int(y), heading, Grid(int(width), int(height)))
    rover.execute(args.commands)
    print(f"Final position: {rover.x} {rover.y} {rover.heading}")
    return 0
