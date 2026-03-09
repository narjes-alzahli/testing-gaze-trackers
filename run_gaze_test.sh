#!/usr/bin/env bash
# Run gaze tracking test using the project venv
set -e
cd "$(dirname "$0")"

if [[ ! -d .venv ]]; then
  echo "Creating venv..."
  python3 -m venv .venv
fi

# On macOS use pre-built dlib (dlib-bin) to avoid CMake build errors
if [[ "$(uname)" == Darwin ]]; then
  echo "Installing requirements (macOS: using pre-built dlib)..."
  .venv/bin/pip install -q -r requirements-macos.txt
else
  echo "Installing requirements (may take a few min if dlib builds from source)..."
  .venv/bin/pip install -q -r requirements.txt
fi

if [[ ! -d GazeTracking/gaze_tracking ]]; then
  echo "GazeTracking repo not found. Run: git clone https://github.com/antoinelame/GazeTracking.git"
  exit 1
fi

echo "Starting gaze test (press Esc to quit)..."
.venv/bin/python python/test_gaze.py
