# EyeGestures (Python)

[EyeGestures](https://github.com/NativeSensors/EyeGestures) – webcam-based gaze point (x, y), fixation and saccade detection.

---

## Option A: Use the official repo (recommended)

You get the library plus the **official examples** (Pygame full-screen demos).

### 1. Clone the repo (if not already done)

From the **project root** (`gaze-track/`):

```bash
cd /Users/narjes/gaze-track
git clone https://github.com/NativeSensors/EyeGestures.git
```

### 2. Create a venv and install from the repo

```bash
cd /Users/narjes/gaze-track
python3 -m venv .venv-eyegestures
source .venv-eyegestures/bin/activate   # macOS/Linux

cd EyeGestures
pip install -r requirements.txt
pip install -e .   # or: pip install .  (if your pip is old, use non-editable)
```

**No install needed:** The examples add the repo to `sys.path`, so you can run them without installing the package. From the `EyeGestures` directory (with the venv that has the deps): `python examples/simple_example_v3.py`.

**Faster install (examples only):** The repo’s full `requirements.txt` includes dev/tool deps (matplotlib, pycocotools, etc.) and can be slow. For just running the examples you only need:

```bash
cd EyeGestures
pip install -r ../eye-gestures/requirements-repo-minimal.txt
pip install -e .
```

That installs: numpy, opencv-python, mediapipe 0.10.8, scikit-learn, scipy, pygame (+ setuptools). Same as the full list for the demos, but skips beautifulsoup4, keyboard, matplotlib, PyAutoGUI, pycocotools, pynput, pytest, screeninfo, xlwt, etc.

The repo’s `requirements.txt` pins MediaPipe 0.10.8, so you avoid the `mp.solutions` error.

### 3. Run an official example

From the **project root** (with venv already set up and activated):

```bash
cd /Users/narjes/gaze-track
source .venv-eyegestures/bin/activate
./eye-gestures/run_repo_example.sh
```

That runs the V3 example. Or run from inside the repo:

```bash
cd EyeGestures
python examples/simple_example_v3.py
# or: python examples/simple_example_v2.py
```

Close the window or press **Ctrl+Q** to quit.

**Mac – use laptop camera instead of iPhone:**  
The examples use camera `0`. If that’s your iPhone (Continuity Camera), edit the example and change the line to the built-in camera, e.g. in `examples/simple_example_v3.py` change:

```python
cap = VideoCapture(0)
```

to:

```python
cap = VideoCapture(1)
```

**Window not showing:** Click **Python** in the Dock or use **Mission Control** to find the window.

---

## Option B: PyPI + our test script (no clone)

If you prefer not to clone the repo, you can install the library from PyPI and use the minimal test script in this folder.

```bash
cd /Users/narjes/gaze-track
source .venv-eyegestures/bin/activate
pip install -r eye-gestures/requirements.txt
python eye-gestures/test_eyegestures.py
```

Our `requirements.txt` pins `mediapipe==0.10.8`. The test script defaults to camera **1** (laptop) on Mac. Use `python eye-gestures/test_eyegestures.py 0` or `1` to pick the device.

---

## Summary

| | Option A (repo) | Option B (PyPI + script) |
|---|----------------|---------------------------|
| **Get** | Clone + `pip install -e .` | `pip install eyeGestures` |
| **Run** | `python examples/simple_example_v3.py` | `python eye-gestures/test_eyegestures.py` |
| **UI** | Full-screen Pygame demo | Small OpenCV window |

Works best with the camera at arm’s length.
