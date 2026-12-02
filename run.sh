#!/usr/bin/env bash
set -euo pipefail

if ! command -v docker >/dev/null 2>&1; then
    echo "Docker is not installed. Please install Docker first."
    exit 1
fi

echo "Building Mars Rover..."
docker build -t mars-rover .

echo "Running Mars Rover demo..."
docker run --rm mars-rover python -m mars_rover \
    --commands "LMLMLMLMM" \
    --position "1 2 N" \
    --grid "5 5"
