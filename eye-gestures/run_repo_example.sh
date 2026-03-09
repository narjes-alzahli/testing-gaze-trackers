#!/usr/bin/env bash
# Run the official EyeGestures example from the cloned repo.
# From project root: ./eye-gestures/run_repo_example.sh
# Or: bash eye-gestures/run_repo_example.sh

set -e
cd "$(dirname "$0")/.."
REPO="EyeGestures"
EXAMPLE="${1:-examples/simple_example_v3.py}"

if [[ ! -d "$REPO" ]]; then
  echo "EyeGestures repo not found. Clone it first:"
  echo "  git clone https://github.com/NativeSensors/EyeGestures.git"
  exit 1
fi

if [[ -d ".venv-eyegestures" ]]; then
  source .venv-eyegestures/bin/activate
fi

cd "$REPO"
python "$EXAMPLE"
