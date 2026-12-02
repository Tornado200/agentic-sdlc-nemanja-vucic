#!/usr/bin/env bash
set -euo pipefail

if ! command -v docker >/dev/null 2>&1; then
    echo "Docker is not installed. Please install Docker first."
    exit 1
fi

echo "Building Mars Rover test image..."
docker build -t mars-rover .

echo "Running tests inside Docker..."
docker run --rm mars-rover
