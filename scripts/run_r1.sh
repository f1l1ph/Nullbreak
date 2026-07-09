#!/usr/bin/env bash
# Run R1: SCUFF-EM parallel plates vs analytic Casimir
# Long pole of Sprint 0 — start Docker build first

set -euo pipefail

echo "=== R1: SCUFF-EM parallel plates ==="
echo "Step 1: Build SCUFF-EM Docker image (this is slow)"
echo "Step 2: Run scuff-cas3d on parallel plates at d=10nm"
echo "Step 3: Compare to analytic: u = -π²ħc/(720d⁴) ≈ -4.3e4 J/m³"
echo "Step 4: Check tolerance ≤ 5%"
echo ""
echo "TODO: implement once SCUFF-EM Docker image is built"
