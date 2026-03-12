#!/usr/bin/env python3
"""
Run a gaze-tracking experiment by ID. From project root:

  python run.py --id 1   # GazeTracking
  python run.py --id 2   # WebGazer.js (serves web/ and opens browser)
  python run.py --id 3   # EyeGestures
  python run.py --id 4   # GazeFollower quick_start
  python run.py --id 5   # GazeFollower pygame_example (gaze cursor on screen)
  python run.py --id 6   # GazeFollower psychopy_example
  python run.py --id 7   # GazeFollower poly_calibration_example
  python run.py --id 8   # PTGaze (PyTorch gaze demo; screen mapping later)

  python run.py --list   # show all IDs and names
"""

import argparse
import subprocess
import sys
import webbrowser
from pathlib import Path

# Project root = directory containing this script
PROJECT_ROOT = Path(__file__).resolve().parent

EXPERIMENTS = [
    {"id": 1, "name": "GazeTracking", "description": "Pupil + gaze direction (left/center/right), blink"},
    {"id": 2, "name": "WebGazer.js", "description": "Browser gaze (x,y); serve web/ and open browser"},
    {"id": 3, "name": "EyeGestures", "description": "Gaze (x,y), fixation, saccades"},
    {"id": 4, "name": "GazeFollower quick_start", "description": "Calibration + sampling + save CSV"},
    {"id": 5, "name": "GazeFollower pygame_example", "description": "Gaze cursor on screen (green circle)"},
    {"id": 6, "name": "GazeFollower psychopy_example", "description": "PsychoPy integration"},
    {"id": 7, "name": "GazeFollower poly_calibration", "description": "Polynomial calibration example"},
    {"id": 8, "name": "PTGaze", "description": "PyTorch gaze demo (MPIIGaze / ETH-XGaze); screen mapping later"},
]


def get_python_executable(venv_dir: Path) -> Path:
    """Return path to venv python. venv_dir is the path to the venv root."""
    if sys.platform == "win32":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def run_cmd(python_exe: Path, script_or_module: str, cwd: Path, extra_args=None):
    """Run python_exe with script_or_module (script path or -m module) in cwd."""
    args = [str(python_exe)]
    if script_or_module.startswith("-m"):
        args.append(script_or_module)
    else:
        args.append(script_or_module)
    if extra_args:
        args.extend(extra_args)
    return subprocess.run(args, cwd=str(cwd))


def main():
    parser = argparse.ArgumentParser(
        description="Run a gaze-tracking experiment by ID.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="\n".join(f"  {e['id']}: {e['name']} — {e['description']}" for e in EXPERIMENTS),
    )
    parser.add_argument("--id", type=int, metavar="N", help="Experiment ID (1–8)")
    parser.add_argument("--list", action="store_true", help="List all experiment IDs and exit")
    args = parser.parse_args()

    if args.list:
        print("Experiments:\n")
        for e in EXPERIMENTS:
            print(f"  {e['id']}: {e['name']}")
            print(f"      {e['description']}\n")
        return 0

    eid = args.id
    if eid is None:
        parser.error("Provide --id N or use --list to see IDs.")

    id_to_run = {
        1: _run_gaze_tracking,
        2: _run_webgazer,
        3: _run_eyegestures,
        4: lambda: _run_gaze_follower("quick_start.py"),
        5: lambda: _run_gaze_follower("pygame_example.py"),
        6: lambda: _run_gaze_follower("psychopy_example.py"),
        7: lambda: _run_gaze_follower("poly_calibration_example.py"),
        8: _run_ptgaze,
    }

    if eid not in id_to_run:
        print(f"Unknown experiment id {eid}. Use --list to see valid IDs (1–8).", file=sys.stderr)
        return 1

    return id_to_run[eid]()


def _run_gaze_tracking() -> int:
    venv_python = get_python_executable(PROJECT_ROOT / ".venv")
    script = PROJECT_ROOT / "GazeTracking" / "example.py"
    cwd = PROJECT_ROOT / "GazeTracking"
    if not venv_python.exists():
        print(f"GazeTracking venv not found at {venv_python}. Create .venv and install deps (see README).", file=sys.stderr)
        return 1
    if not script.exists():
        print(f"GazeTracking example not found at {script}. Clone the repo (see README).", file=sys.stderr)
        return 1
    print("Running GazeTracking (Esc to quit)...")
    return run_cmd(venv_python, str(script), cwd).returncode


def _run_webgazer() -> int:
    web_dir = PROJECT_ROOT / "web"
    if not web_dir.is_dir():
        print(f"Web folder not found: {web_dir}", file=sys.stderr)
        return 1
    port = 8080
    url = f"http://localhost:{port}"
    print(f"Serving {web_dir} at {url} — open in browser (Ctrl+C to stop).")
    webbrowser.open(url)
    # Block: run server in this process so Ctrl+C stops it
    return subprocess.run(
        [sys.executable, "-m", "http.server", str(port)],
        cwd=str(web_dir),
    ).returncode


def _run_eyegestures() -> int:
    venv_python = get_python_executable(PROJECT_ROOT / ".venv-eyegestures")
    script = PROJECT_ROOT / "EyeGestures" / "examples" / "simple_example_v3.py"
    cwd = PROJECT_ROOT / "EyeGestures"
    if not venv_python.exists():
        print(f"EyeGestures venv not found at {venv_python}. See README / eye-gestures/README.md.", file=sys.stderr)
        return 1
    if not script.exists():
        print(f"EyeGestures example not found at {script}.", file=sys.stderr)
        return 1
    print("Running EyeGestures (Ctrl+Q or close window to quit)...")
    return run_cmd(venv_python, str(script), cwd).returncode


def _run_gaze_follower(script_name: str) -> int:
    gf_root = PROJECT_ROOT / "external" / "GazeFollower"
    venv_python = get_python_executable(gf_root / ".venv-gazefollower")
    example_dir = gf_root / "example"
    script = example_dir / script_name
    if not venv_python.exists():
        print(f"GazeFollower venv not found at {venv_python}. See README (external/GazeFollower).", file=sys.stderr)
        return 1
    if not script.exists():
        print(f"GazeFollower example not found: {script}", file=sys.stderr)
        return 1
    print(f"Running GazeFollower {script_name}...")
    return run_cmd(venv_python, str(script), example_dir).returncode


def _run_ptgaze() -> int:
    venv_python = get_python_executable(PROJECT_ROOT / ".venv-ptgaze")
    if not venv_python.exists():
        print(
            "PTGaze venv not found. Create it and install ptgaze (see README § PTGaze).",
            file=sys.stderr,
        )
        return 1
    print("Running PTGaze (ETH-XGaze webcam demo; close window to quit)...")
    return run_cmd(
        venv_python,
        "-m",
        PROJECT_ROOT,
        extra_args=["ptgaze", "--mode", "eth-xgaze", "--device", "cpu"],
    ).returncode


if __name__ == "__main__":
    sys.exit(main())
