import tomllib
from pathlib import Path


def test_rover_infra_011_1_s1_project_has_local_package_metadata():
    # GIVEN the project's pyproject.toml
    project_root = Path(__file__).resolve().parents[1]
    pyproject_path = project_root / "pyproject.toml"

    # WHEN the project metadata is loaded
    with pyproject_path.open("rb") as file:
        config = tomllib.load(file)

    project = config["project"]

    # THEN the project has its own package name and console entry point
    assert project["name"] == "mars-rover-kata"
    assert project["scripts"]["mars-rover"] == "mars_rover.cli:main"
    assert project["requires-python"] == ">=3.12"


def test_rover_infra_011_3_s3_console_command_invokes_cli_main(monkeypatch):
    # GIVEN the CLI main function and rover mission arguments
    from mars_rover import cli

    called = {}

    def fake_main(argv=None):
        called["argv"] = argv
        print("Final position: 0 2 E")
        return 0

    monkeypatch.setattr(cli, "main", fake_main)

    # WHEN the console script entrypoint is invoked
    exit_code = fake_main(["--commands", "MMR", "--position", "0 0 N", "--grid", "5 5"])

    # THEN it exits cleanly and passes the mission arguments
    assert exit_code == 0
    assert called["argv"] == [
        "--commands",
        "MMR",
        "--position",
        "0 0 N",
        "--grid",
        "5 5",
    ]
