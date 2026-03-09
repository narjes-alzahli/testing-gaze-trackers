# Gaze tracking tests

Test three ready-made gaze tracking options using your laptop camera (no custom ML). All use a normal webcam; no special hardware.

---

## 1. GazeTracking (Python)

**Library:** [GazeTracking](https://github.com/antoinelame/GazeTracking) (OpenCV + dlib)  
**Output:** Pupil position, gaze direction (left / center / right), blink detection.

### Setup

```bash
cd /Users/narjes/gaze-track
git clone https://github.com/antoinelame/GazeTracking.git
python3 -m venv .venv
source .venv/bin/activate
```

**macOS (recommended):** use pre-built dlib to avoid CMake build errors:

```bash
pip install -r requirements-macos.txt
```

**Other platforms:** install CMake, then `pip install -r requirements.txt`. If dlib fails to build on macOS, use `requirements-macos.txt` instead.

### Run

From the project root with venv activated:

```bash
cd /Users/narjes/gaze-track
source .venv/bin/activate
```

**Demo with pupil coords (recommended on macOS):**

```bash
python python/example_macos.py
```

**With a specific camera index** (e.g. 0 = built-in, 1 = external):

```bash
CAMERA_INDEX=0 python python/example_macos.py
```

**Other run options:**

- Simple gaze-only window: `python python/test_gaze.py`
- Repo’s original example: `python GazeTracking/example.py`

Press **Esc** in the window to quit (or Ctrl+C in the terminal).

---

## 2. WebGazer.js (browser)

**Library:** [WebGazer.js](https://webgazer.cs.brown.edu/) (JavaScript, runs in the browser)  
**Output:** Gaze position (x, y) on the page; self-calibrates from clicks/cursor.

### Setup

No install. Serve the `web/` folder over HTTP (required for camera access).

### Run

```bash
cd /Users/narjes/gaze-track/web
npx serve .
# or: python3 -m http.server 8080
```

Open the URL shown (e.g. http://localhost:3000) and allow camera access. Click around the page while looking at the cursor to calibrate.

---

## 3. EyeGestures (Python) – gaze gestures

**Library:** [EyeGestures](https://github.com/NativeSensors/EyeGestures) (MediaPipe + scikit-learn)  
**Output:** Gaze point (x, y), fixation, saccades.

**Setup and run:** See **[eye-gestures/README.md](eye-gestures/README.md)**. Recommended: clone the repo and run the official examples (`EyeGestures/examples/simple_example_v3.py`). Alternative: install from PyPI and use the script `eye-gestures/test_eyegestures.py`.

---

## Summary

|                | GazeTracking (Python) | WebGazer.js (browser) | EyeGestures (Python) |
|----------------|------------------------|------------------------|------------------------|
| **Install**    | Clone repo + pip       | None                   | Clone repo or pip; see eye-gestures/README.md |
| **Output**     | Left/center/right, blink | (x, y) on screen     | (x, y), fixation, saccades |
| **Calibration**| None                   | Clicks / cursor        | Gaze at window        |
| **Use case**   | Desktop, scripts       | Web apps, studies      | Desktop, accessibility |
