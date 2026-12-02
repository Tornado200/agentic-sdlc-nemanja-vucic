# Mars Rover Kata — Agentic SDLC Final Project

Final project for **Module 6** of the *Agentic SDLC: Building a Software Factory* course, implementing the **Mars Rover** kata using Test-Driven Development (TDD), arc42 architecture documentation, user stories with Pareto (80/20) prioritization, Docker containerization, CI/CD pipelines, and Sphinx documentation published on GitHub Pages.

## What the Kata Solves

The Mars Rover kata simulates a rover moving across a bounded rectangular grid in response to command sequences (`L` to turn left 90°, `R` to turn right 90°, and `M` to move forward one cell). The implementation validates commands, enforces grid boundaries and obstacles, preserves the last valid position on blocked or invalid runs, and reports clear diagnostics with deterministic exit codes.

## Tech Stack and Architecture Overview

- **Language & Tooling:** Python 3.12+, `argparse`, `pytest`, `black`, `isort`, `ruff`, `bandit`
- **Containerization & CI/CD:** Docker (`Dockerfile`) and GitHub Actions (`ci.yml` for build/test verification, `docs-deploy.yml` for Sphinx build and GitHub Pages deployment)
- **Documentation:** Sphinx with MyST Markdown (`docs/conf.py`, `docs/index.rst`) published to GitHub Pages
- **Architecture:** Modular monolith structured around bounded contexts (**CLI**, **Validation/Parser**, **Navigation**, **Grid**, and **State**), documented across 12 arc42 chapters in `docs/architecture/` and user stories in `docs/user-stories/`

## Documentation

- **Live Documentation (GitHub Pages):** [https://tornado200.github.io/agentic-sdlc-nemanja-vucic/](https://tornado200.github.io/agentic-sdlc-nemanja-vucic/)
- **arc42 Architecture:** `docs/architecture/`
- **User Stories & Pareto Plan:** `docs/user-stories/`

## Running Tests

    pytest -q

## Running the CLI

    python -m mars_rover --commands "LMLMLMLMM" --position "1 2 N" --grid "5 5"

Expected output on success (`exit code 0`):

    Final position: 1 3 N

Invalid commands, boundary violations, or obstacle hits write diagnostics to `stderr` and exit with code `1`; usage errors (for example a missing argument) exit with code `2`.

## Docker

    docker build -t kata-tests .
    docker run --rm kata-tests

The default `docker run` executes the test suite. To run the rover itself:

    docker run --rm kata-tests python -m mars_rover --commands "LMLMLMLMM" --position "1 2 N" --grid "5 5"

Expected output: `Final position: 1 3 N`

## Building Sphinx Documentation Locally

    python -m sphinx -b html docs docs/_build/html

## Project Structure Overview

- `mars_rover/` — Rover navigation, grid boundary/obstacle rules, command validation, and CLI entry point
- `tests/` — Unit and CLI test suite (`pytest`)
- `docs/architecture/` — 12 arc42 architecture chapters and PlantUML/SVG diagrams
- `docs/user-stories/` — User story inventory, Pareto prioritization, and story bundles
- `docs/` — Sphinx configuration (`conf.py`, `index.rst`) and generated build output (`_build/`, gitignored)
- `.github/workflows/` — CI test pipeline (`ci.yml`) and GitHub Pages documentation workflow (`docs-deploy.yml`)
- `LICENSE` — MIT License

## Development Notes (Agents & Manual TDD/BDD)

This project builds on workflows and artifacts from Modules 1–5 (Git workflow, arc42 architecture, user stories, CI/CD, and TDD/BDD). After reaching AI agent usage quotas during implementation, core domain logic, CLI error handling, tests, and documentation/deployment updates were completed manually following TDD/BDD principles and verified with `pytest`, linters, and Sphinx builds.

## Author Information

- **Author:** Nemanja Vučić
- **Repository:** [https://github.com/Tornado200/agentic-sdlc-nemanja-vucic](https://github.com/Tornado200/agentic-sdlc-nemanja-vucic)

## Course Progress

- [x] Module 1: Git — workflow agent
- [x] Module 2: Software Architecture — arc42 design agent
- [x] Module 3: Software Requirements — user story derivation agent
- [x] Module 4: CI/CD — deployment pipeline agent
- [x] Module 5: TDD/BDD — multi-agent test system
- [x] Module 6: Final Project — Mars Rover kata, Sphinx docs & GitHub Pages


## Quick Start (Defense)

Requirements: Git and Docker.

Run the rover demo:

    ./run.sh

Run the test suite:

    ./test.sh

Alternatively, use Make:

    make build
    make demo
    make test

The application and its dependencies run inside Docker, so a local Python
installation or virtual environment is not required.
