# Gaze tracking for cursor control (accessibility)

Webcam-based gaze trackers with one launcher. No custom ML; no special hardware.

---

## Run

From the project root:

```bash
python run.py --list      # list experiments
python run.py --id 5      # run one (e.g. 5 = GazeFollower gaze cursor on screen)
```

| ID | Experiment |
|----|------------|
| 1 | GazeTracking |
| 2 | WebGazer.js (browser) |
| 3 | EyeGestures |
| 4 | GazeFollower quick_start |
| 5 | GazeFollower pygame_example (gaze cursor on screen) |
| 6 | GazeFollower psychopy_example |
| 7 | GazeFollower poly_calibration_example |
| 8 | PTGaze |

---

## Install (setup once per option)

**1. GazeTracking** — Clone repo, create venv, install deps (needs CMake for dlib):

```bash
git clone https://github.com/antoinelame/GazeTracking.git
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

**2. WebGazer.js** — No install. `run.py --id 2` serves `web/` and opens the browser.

**3. EyeGestures** — See [eye-gestures/README.md](eye-gestures/README.md). Venv `.venv-eyegestures`, then `pip install -r eye-gestures/requirements-repo-minimal.txt` and `pip install -e EyeGestures`.

**4–7. GazeFollower** — Repo is in `external/GazeFollower`. Create venv and install:

```bash
cd external/GazeFollower
python -m venv .venv-gazefollower
# Windows: .\.venv-gazefollower\Scripts\Activate.ps1
# macOS/Linux: source .venv-gazefollower/bin/activate
pip install -r requirements.txt
pip install -e .
```

Optional for examples 6 and 7: `pip install psychopy`, `pip install joblib scikit-learn`.

**8. PTGaze** — From project root:

```bash
python -m venv .venv-ptgaze
# Windows: .\.venv-ptgaze\Scripts\Activate.ps1
# macOS/Linux: source .venv-ptgaze/bin/activate
pip install ptgaze
```

Use `--device cpu` if you don’t have a GPU.
