from mars_rover.grid import Grid


def test_rover_be_003_1_s1_negative_coordinates_are_rejected():
    # GIVEN a 3x3 grid
    grid = Grid(width=3, height=3)

    # WHEN checking a move into (-1, 2)
    allowed, reason, message = grid.check_move(-1, 2)

    # THEN it is rejected as a boundary violation with exact dimensions
    assert allowed is False
    assert reason == "Boundary violation"
    assert message == "Position (-1, 2) outside grid bounds (3x3)"


def test_rover_be_003_1_s2_upper_bound_is_exclusive():
    # GIVEN a 3x3 grid (valid 0..2)
    grid = Grid(width=3, height=3)

    # WHEN checking exclusive upper bounds vs valid top-right corner
    for x, y in [(3, 2), (2, 3)]:
        allowed, reason, _ = grid.check_move(x, y)
        assert allowed is False
        assert reason == "Boundary violation"

    allowed, reason, message = grid.check_move(2, 2)
    assert allowed is True
    assert reason is None
    assert message is None


def test_rover_be_003_1_s3_in_bounds_coordinates_pass_boundary_check():
    # GIVEN a 5x5 grid with no obstacles
    grid = Grid(width=5, height=5)

    # WHEN checking valid interior and origin coordinates
    for x, y in [(0, 0), (2, 3)]:
        allowed, reason, message = grid.check_move(x, y)
        assert allowed is True
        assert reason is None
        assert message is None


def test_rover_be_003_2_s1_configured_obstacle_blocks_move():
    # GIVEN a 3x3 grid with obstacles at (0, 2) and (1, 2)
    grid = Grid(width=3, height=3, obstacles={(0, 2), (1, 2)})

    # WHEN checking a move into obstacle (0, 2)
    allowed, reason, message = grid.check_move(0, 2)

    # THEN it is blocked with the exact obstacle reason and message
    assert allowed is False
    assert reason == "Obstacle blocked"
    assert message == "Movement blocked by obstacle at (0, 2)"


def test_rover_be_003_2_s2_s3_free_cell_allowed_and_all_obstacles_honoured():
    # GIVEN a 3x3 grid with obstacles at (0, 2) and (1, 2)
    obstacles = {(0, 2), (1, 2)}
    grid = Grid(width=3, height=3, obstacles=obstacles)

    # WHEN checking a free in-bounds cell vs all configured obstacles
    allowed, reason, message = grid.check_move(0, 1)
    assert allowed is True
    assert reason is None
    assert message is None

    for ox, oy in obstacles:
        blocked, block_reason, _ = grid.check_move(ox, oy)
        assert blocked is False
        assert block_reason == "Obstacle blocked"


def test_rover_be_003_3_s1_s2_boundary_checked_before_obstacle():
    # GIVEN a 3x3 grid where an out-of-bounds cell is also in obstacles
    grid = Grid(width=3, height=3, obstacles={(3, 2), (1, 2)})

    # WHEN checking the out-of-bounds obstacle cell vs in-bounds obstacle cell
    allowed_oob, reason_oob, msg_oob = grid.check_move(3, 2)
    assert allowed_oob is False
    assert reason_oob == "Boundary violation"
    assert "outside grid bounds (3x3)" in (msg_oob or "")

    allowed_obs, reason_obs, msg_obs = grid.check_move(1, 2)
    assert allowed_obs is False
    assert reason_obs == "Obstacle blocked"
    assert "Movement blocked by obstacle at (1, 2)" in (msg_obs or "")
