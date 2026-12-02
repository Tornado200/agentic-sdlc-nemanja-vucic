import subprocess  # nosec B404
import sys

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


def test_rover_fe_002_1_s1_invalid_sequence_prints_error_and_no_final_position(
    capsys,
):
    # GIVEN arguments with an invalid command sequence
    argv = ["--commands", "LMXRM", "--position", "1 2 N", "--grid", "5 5"]

    # WHEN the operator runs the CLI
    exit_code = main(argv)

    # THEN stderr has the error, stdout has no final position, exit code is 1
    captured = capsys.readouterr()
    assert "Error: Invalid command 'X' in sequence" in captured.err
    assert "Final position" not in captured.out
    assert exit_code == 1


def test_rover_fe_002_1_s2_message_names_the_offending_character(capsys):
    # GIVEN any validation failure caused by an invalid character
    argv = ["--commands", "MMZ", "--position", "0 0 N", "--grid", "5 5"]

    # WHEN the CLI formats the error
    main(argv)

    # THEN the message quotes the character and says "in sequence"
    err = capsys.readouterr().err
    assert "'Z'" in err
    assert "in sequence" in err


def test_rover_fe_002_1_s3_successful_run_has_no_error_output(capsys):
    # GIVEN a valid sequence
    argv = ["--commands", "LMLMLMLMM", "--position", "1 2 N", "--grid", "5 5"]

    # WHEN the CLI runs
    exit_code = main(argv)

    # THEN stdout has the final position, stderr is empty, exit code is 0
    captured = capsys.readouterr()
    assert captured.out == "Final position: 1 3 N\n"
    assert captured.err == ""
    assert exit_code == 0


def test_rover_fe_002_2_s1_usage_and_domain_errors_use_different_exit_codes(capsys):
    # GIVEN one usage error and one domain validation error
    with pytest.raises(SystemExit) as usage:
        main(["--position", "0 0 N", "--grid", "5 5"])
    domain = main(["--commands", "Z", "--position", "0 0 N", "--grid", "5 5"])

    # WHEN both are reported
    errors = capsys.readouterr().err

    # THEN usage exits 2, domain exits 1, both write only to stderr
    assert usage.value.code == 2
    assert domain == 1
    assert "Invalid command 'Z'" in errors


def test_rover_fe_003_1_s1_obstacle_error_reports_reason_and_current_position(
    capsys, monkeypatch
):
    # GIVEN a 3x3 grid with obstacle at (0, 2) and rover starting at (0, 0, N)
    from mars_rover import cli

    orig_grid = cli.Grid
    monkeypatch.setattr(
        cli,
        "Grid",
        lambda w, h, obstacles=None: orig_grid(w, h, obstacles={(0, 2), (1, 2)}),
    )

    # WHEN executing "MMMM" via CLI
    exit_code = main(["--commands", "MMMM", "--position", "0 0 N", "--grid", "3 3"])

    # THEN stderr has error and current position; no Final position on stdout; exit 1
    captured = capsys.readouterr()
    assert "Error: Movement blocked by obstacle at (0, 2)" in captured.err
    assert "Current position: 0 1 N" in captured.err
    assert "Final position:" not in captured.out
    assert exit_code == 1


def test_rover_fe_003_1_s2_boundary_error_reports_reason_and_current_position(capsys):
    # GIVEN a rover at (0, 2, W) on a 3x3 grid and move "M" toward (-1, 2)
    exit_code = main(["--commands", "M", "--position", "0 2 W", "--grid", "3 3"])

    # THEN stderr has boundary error and position; no Final position on stdout; exit 1
    captured = capsys.readouterr()
    assert "Error: Position (-1, 2) outside grid bounds (3x3)" in captured.err
    assert "Current position: 0 2 W" in captured.err
    assert "Final position:" not in captured.out
    assert exit_code == 1


def test_rover_fe_001_1_s4_module_entry_point_runs_the_cli():
    # GIVEN the package is run as a module

    # WHEN python -m mars_rover is invoked with the canonical mission
    result = subprocess.run(  # nosec B603
        [
            sys.executable,
            "-m",
            "mars_rover",
            "--commands",
            "LMLMLMLMM",
            "--position",
            "1 2 N",
            "--grid",
            "5 5",
        ],
        capture_output=True,
        text=True,
    )

    # THEN it prints the final position and exits with 0
    assert result.stdout.strip() == "Final position: 1 3 N"
    assert result.returncode == 0
