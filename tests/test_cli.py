import pytest

from mars_rover.cli import main


def test_rover_fe_001_1_s1_valid_invocation_prints_final_position(capsys):
    # GIVEN the arguments for the canonical mission
    argv = ["--commands", "LMLMLMLMM", "--position", "1 2 N", "--grid", "5 5"]

    # WHEN the CLI is run
    exit_code = main(argv)

    # THEN stdout has the final position and the exit code is 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "Final position: 1 3 N"
    assert exit_code == 0


def test_rover_fe_001_1_s2_output_is_a_single_line_in_exact_format(capsys):
    # GIVEN a successful execution ending at (1, 3, N)
    argv = ["--commands", "LMLMLMLMM", "--position", "1 2 N", "--grid", "5 5"]

    # WHEN the CLI formats its result
    main(argv)

    # THEN stdout is exactly one line with no extra output
    assert capsys.readouterr().out == "Final position: 1 3 N\n"


def test_rover_fe_001_1_s3_position_with_internal_spaces_is_split(capsys):
    # GIVEN a quoted position string with internal spaces
    argv = ["--commands", "M", "--position", "0 0 E", "--grid", "5 5"]

    # WHEN the CLI parses it
    main(argv)

    # THEN it is split into x, y and heading and the rover moves east
    assert capsys.readouterr().out.strip() == "Final position: 1 0 E"


def test_rover_fe_001_2_s1_help_lists_the_three_arguments(capsys):
    # GIVEN the CLI is invoked with --help
    # WHEN help is rendered
    with pytest.raises(SystemExit) as exc:
        main(["--help"])

    # THEN the three arguments are listed and the exit code is 0
    out = capsys.readouterr().out
    assert exc.value.code == 0
    assert "--commands" in out
    assert "--position" in out
    assert "--grid" in out


def test_rover_fe_001_2_s2_success_and_usage_error_exit_codes_differ(capsys):
    # GIVEN one successful run and one run missing a required argument
    ok = main(["--commands", "M", "--position", "0 0 N", "--grid", "5 5"])

    # WHEN the second run is executed
    with pytest.raises(SystemExit) as exc:
        main(["--position", "0 0 N", "--grid", "5 5"])

    # THEN success exits 0 and the usage error exits non-zero
    assert ok == 0
    assert exc.value.code != 0
