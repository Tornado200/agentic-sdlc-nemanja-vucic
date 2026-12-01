# Mars Rover Kata — Agentic SDLC Final Project

Final project for the **Agentic SDLC: Building a Software Factory** course (Module 6), implementing the **Mars Rover** kata using a TDD/BDD workflow, arc42 architecture documentation, user stories with Pareto (80/20) prioritization, Docker containerization, CI, and Sphinx documentation published via GitHub Pages.

## Documentation

- **Live Documentation (GitHub Pages):** [https://tornado200.github.io/agentic-sdlc-nemanja-vucic/](https://tornado200.github.io/agentic-sdlc-nemanja-vucic/)
- **arc42 Architecture:** `docs/architecture/`
- **User Stories & Pareto Plan:** `docs/user-stories/`

## Running Tests

    pytest -q

## Running the CLI

    python -m mars_rover.cli --commands "LMLMLMLMM" --position "1 2 N" --grid "5 5"

Expected output on success (`exit code 0`):

    Final position: 1 3 N

Domain validation, boundary, or obstacle errors write diagnostics to `stderr` and exit with code `1`.

## Docker

    docker build -t kata-tests .
    docker run --rm kata-tests

## Building Sphinx Documentation Locally

    python -m sphinx -b html docs docs/_build/html

## Development Notes (Agents & Manual TDD/BDD)

This project builds on artifacts and workflows from Modules 1–5 (Git workflow, arc42 architecture, user stories, CI/CD, and TDD/BDD). After reaching AI agent usage quotas during implementation, core domain logic, CLI error handling, tests, and documentation/deployment refinements were completed manually following TDD/BDD principles and verified with `pytest`, linters, and Sphinx builds.

## Course Progress

- [x] Module 1: Git — workflow agent
- [x] Module 2: Software Architecture — arc42 design agent
- [x] Module 3: Software Requirements — user story derivation agent
- [x] Module 4: CI/CD — deployment pipeline agent
- [x] Module 5: TDD/BDD — multi-agent test system
- [x] Module 6: Final Project — Mars Rover kata, Sphinx docs & GitHub Pages
