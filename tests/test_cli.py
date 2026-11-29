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
