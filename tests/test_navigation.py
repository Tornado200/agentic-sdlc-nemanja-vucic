import pytest

from mars_rover.grid import BoundaryError, Grid, ObstacleError
from mars_rover.navigation import Rover
from mars_rover.validation import InvalidCommandError


def test_rover_be_001_2_s1_four_left_turns_cycle_to_north_and_keep_position():
    # GIVEN the rover is at (2, 2) facing N
    rover = Rover(x=2, y=2, heading="N")

    # WHEN TurnLeft is applied four times
    headings = []
    for _ in range(4):
        rover.turn_left()
        headings.append(rover.heading)

    # THEN the heading cycles N -> W -> S -> E -> N
    assert headings == ["W", "S", "E", "N"]
    # AND the position remains (2, 2) throughout
    assert (rover.x, rover.y) == (2, 2)


def test_rover_be_001_2_s2_four_right_turns_cycle_to_north_and_keep_position():
    # GIVEN the rover is at (2, 2) facing N
    rover = Rover(x=2, y=2, heading="N")

    # WHEN TurnRight is applied four times
    headings = []
    for _ in range(4):
        rover.turn_right()
        headings.append(rover.heading)

    # THEN the heading cycles N -> E -> S -> W -> N
    assert headings == ["E", "S", "W", "N"]
    # AND the position remains (2, 2) throughout
    assert (rover.x, rover.y) == (2, 2)


def test_rover_be_001_2_s3_rotation_never_changes_coordinates():
    # GIVEN a rover at any position and heading
    rover = Rover(x=1, y=3, heading="E")

    # WHEN any L or R operation is applied
    for turn in (rover.turn_left, rover.turn_right, rover.turn_left):
        turn()

    # THEN (x, y) is unchanged and only the heading is updated
    assert (rover.x, rover.y) == (1, 3)
    assert rover.heading == "N"


def test_rover_be_001_3_s1_forward_movement_follows_heading_arithmetic():
    # GIVEN a rover at (1, 2) on a 5x5 grid
    expected = {"N": (1, 3), "S": (1, 1), "E": (2, 2), "W": (0, 2)}

    for heading, position in expected.items():
        rover = Rover(x=1, y=2, heading=heading)

        # WHEN MoveForward is applied facing each heading
        rover.move_forward()

        # THEN the position changes by one unit on the correct axis
        assert (rover.x, rover.y) == position


def test_rover_be_001_3_s2_grid_validation_precedes_state_commit():
    # GIVEN a rover at (0, 2) facing W on a 3x3 grid
    rover = Rover(x=0, y=2, heading="W", grid=Grid(width=3, height=3))

    # WHEN MoveForward would leave the grid
    with pytest.raises(BoundaryError):
        rover.move_forward()

    # THEN the move is rejected and the state is unchanged
    assert (rover.x, rover.y, rover.heading) == (0, 2, "W")


def test_rover_be_001_3_s3_interior_moves_are_always_legal():
    # GIVEN a 5x5 grid with no obstacles and a rover at (2, 2)
    grid = Grid(width=5, height=5)

    for heading, position in {
        "N": (2, 3),
        "S": (2, 1),
        "E": (3, 2),
        "W": (1, 2),
    }.items():
        rover = Rover(x=2, y=2, heading=heading, grid=grid)

        # WHEN MoveForward is applied in any heading
        moved = rover.move_forward()

        # THEN the move is accepted and one axis changes by one unit
        assert moved is True
        assert (rover.x, rover.y) == position


def test_rover_story_001_s2_turn_only_sequence_rotates_without_moving():
    # GIVEN a 5x5 grid and the rover at (0, 0) facing N
    rover = Rover(x=0, y=0, heading="N", grid=Grid(width=5, height=5))

    # WHEN the sequence "RRRR" is executed
    rover.execute("RRRR")

    # THEN the final state is (0, 0) facing N
    assert (rover.x, rover.y, rover.heading) == (0, 0, "N")


def test_rover_story_001_s3_movement_follows_the_current_heading():
    # GIVEN a 5x5 grid and the rover at (0, 0) facing E
    rover = Rover(x=0, y=0, heading="E", grid=Grid(width=5, height=5))

    # WHEN the sequence "MMLMLM" is executed
    rover.execute("MMLMLM")

    # THEN the final state is (1, 1) facing W
    assert (rover.x, rover.y, rover.heading) == (1, 1, "W")


def test_rover_story_001_s1_canonical_sequence_produces_expected_position():
    # GIVEN a 5x5 grid and the rover at (1, 2) facing N
    rover = Rover(x=1, y=2, heading="N", grid=Grid(width=5, height=5))

    # WHEN the sequence "LMLMLMLMM" is executed
    rover.execute("LMLMLMLMM")

    # THEN the final state is (1, 3) facing N
    assert (rover.x, rover.y, rover.heading) == (1, 3, "N")


def test_rover_story_001_s4_state_reflects_every_successful_operation():
    # GIVEN a 5x5 grid and the rover at (1, 2) facing N
    rover = Rover(x=1, y=2, heading="N", grid=Grid(width=5, height=5))
    states = []

    # WHEN each operation of "LMLMLMLMM" is applied one by one
    for command in "LMLMLMLMM":
        rover.execute(command)
        states.append((rover.x, rover.y, rover.heading))

    # THEN the state is updated after each operation and ends at (1, 3, N)
    assert states[0] == (1, 2, "W")
    assert states[1] == (0, 2, "W")
    assert states[-1] == (1, 3, "N")


def test_rover_be_002_2_s3_invalid_sequence_leaves_rover_state_untouched():
    # GIVEN a rover at (1, 2) facing N on a 5x5 grid
    rover = Rover(x=1, y=2, heading="N", grid=Grid(width=5, height=5))

    # WHEN a sequence with an invalid character is executed
    with pytest.raises(InvalidCommandError):
        rover.execute("LMXRM")

    # THEN no operation was applied and the state is unchanged
    assert (rover.x, rover.y, rover.heading) == (1, 2, "N")


def test_rover_be_002_4_s2_corrected_rerun_starts_from_the_initial_state():
    # GIVEN a failed run followed by a corrected run from the same start
    rover = Rover(x=1, y=2, heading="N", grid=Grid(width=5, height=5))
    with pytest.raises(InvalidCommandError):
        rover.execute("LMXRM")

    # WHEN the corrected sequence is executed
    rover.execute("LMLMLMLMM")

    # THEN it starts at (1, 2, N) and ends at (1, 3, N)
    assert (rover.x, rover.y, rover.heading) == (1, 3, "N")


def test_rover_be_003_4_s1_successful_moves_before_obstacle_persist():
    # GIVEN start (0, 0, N), obstacles at (0, 2) and (1, 2), and sequence "MMMM"
    rover = Rover(
        x=0, y=0, heading="N", grid=Grid(width=3, height=3, obstacles={(0, 2), (1, 2)})
    )

    # WHEN executing the sequence
    with pytest.raises(ObstacleError) as exc:
        rover.execute("MMMM")

    # THEN it stops at (0, 1, N) and reports the obstacle at (0, 2)
    assert "Movement blocked by obstacle at (0, 2)" in str(exc.value)
    assert (rover.x, rover.y, rover.heading) == (0, 1, "N")


def test_rover_be_003_4_s2_s3_s4_first_or_third_blocked_move_halts_with_detail():
    # GIVEN S2: start (1, 1, N) with obstacle at (1, 2)
    rover_s2 = Rover(
        x=1, y=1, heading="N", grid=Grid(width=3, height=3, obstacles={(1, 2)})
    )
    with pytest.raises(ObstacleError) as exc_s2:
        rover_s2.execute("M")
    assert "(1, 2)" in str(exc_s2.value)
    assert (rover_s2.x, rover_s2.y, rover_s2.heading) == (1, 1, "N")

    # GIVEN S3/S4: start (0, 0, N), sequence "RMMM" where 3rd op hits obstacle at (1, 0)
    rover_s3 = Rover(
        x=0, y=0, heading="N", grid=Grid(width=3, height=3, obstacles={(1, 0)})
    )
    with pytest.raises(ObstacleError) as exc_s3:
        rover_s3.execute("RMMM")
    assert "Movement blocked by obstacle at (1, 0)" in str(exc_s3.value)
    assert (rover_s3.x, rover_s3.y, rover_s3.heading) == (0, 0, "E")
