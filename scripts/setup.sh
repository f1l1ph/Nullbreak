#!/usr/bin/env bash
# Setup script for nullbreak
# Installs Python dependencies via uv (if available) or pip

set -euo pipefail

echo "=== NULLBREAK setup ==="

# Check Python
if ! command -v python3 &>/dev/null; then
    echo "ERROR: python3 not found"
    exit 1
fi

echo "Python: $(python3 --version)"

# Check uv
if command -v uv &>/dev/null; then
    echo "uv: $(uv --version)"
    for pkg in foundry surrogate harness; do
        echo "Installing $pkg via uv..."
        uv pip install -e "$pkg/" || echo "WARN: failed to install $pkg"
    done
else
    echo "uv not found, using pip..."
    for pkg in foundry surrogate harness; do
        echo "Installing $pkg via pip..."
        pip install -e "$pkg/" || echo "WARN: failed to install $pkg"
    done
fi

echo "=== Setup complete ==="
echo "Next: build Docker images (docker build -f docker/scuffem.Dockerfile -t nullbreak/scuffem .)"
