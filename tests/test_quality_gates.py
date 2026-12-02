from pathlib import Path


def test_rover_infra_012_1_s1_ci_workflow_enforces_quality_gates():
    # GIVEN the CI workflow and pyproject configuration
    project_root = Path(__file__).resolve().parents[1]
    ci_content = (project_root / ".github" / "workflows" / "ci.yml").read_text(
        encoding="utf-8"
    )
    pyproject_content = (project_root / "pyproject.toml").read_text(encoding="utf-8")

    # WHEN inspecting quality gate checks
    assert "ruff check ." in ci_content
    assert "black --check ." in ci_content
    assert "isort --check-only ." in ci_content
    assert "--cov-fail-under=80" in ci_content
    assert "[tool.ruff]" in pyproject_content
    assert "[tool.black]" in pyproject_content
    assert "[tool.isort]" in pyproject_content
