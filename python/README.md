# Python gaze tracking (GazeTracking)

Uses the [GazeTracking](https://github.com/antoinelame/GazeTracking) library: webcam-based pupil position and gaze direction (left/center/right, blink).

## 1. Clone the library

GazeTracking is not on PyPI; clone it into this repo:

```bash
cd /Users/narjes/gaze-track
git clone https://github.com/antoinelame/GazeTracking.git
```

## 2. Install dependencies

**macOS (recommended):** Use pre-built dlib to avoid CMake/build errors. Run from the **project root** (`gaze-track/`), not from inside `GazeTracking/`:

```bash
cd /Users/narjes/gaze-track
source .venv/bin/activate
pip install -r requirements-macos.txt
```

**Other platforms or build-from-source:** Install CMake (`brew install cmake` on macOS), then:

```bash
pip install -r requirements.txt
```

If `dlib` fails to build (e.g. "Compatibility with CMake < 3.5 has been removed"), use `requirements-macos.txt` on macOS instead.

## 3. Run the demo

From the **project root** (with venv activated):

```bash
cd /Users/narjes/gaze-track
source .venv/bin/activate
```

**Option A – macOS-friendly demo** (recommended on Mac: uses AVFoundation, tries camera 0 then 1):

```bash
python python/example_macos.py
```

**Option B – Simple gaze-only window:**

```bash
python python/test_gaze.py
```

**Option C – Repo’s original example** (same as Option A but from the cloned repo; needs warm-up on macOS):

```bash
python GazeTracking/example.py
```

**Camera index:** The scripts try **camera index 0** first, then **1** if 0 gives no image. To force a specific camera (e.g. built-in = 0, external = 1):

```bash
CAMERA_INDEX=1 python python/example_macos.py
```

- You should see a window with the webcam feed and gaze direction (Looking left/center/right). Pupil coordinates appear in Option A and C.
- Press **Esc** in the window to quit (or Ctrl+C in the terminal).
