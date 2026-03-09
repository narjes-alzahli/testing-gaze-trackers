#!/usr/bin/env python3
"""
Same as GazeTracking/example.py but uses AVFoundation on macOS and tolerates
brief frame dropouts so the camera stays on. Run from project root.
"""
import os
import sys
import time
from pathlib import Path

repo = Path(__file__).resolve().parent.parent / "GazeTracking"
if not repo.exists():
    print("GazeTracking repo not found. Run from project root: git clone https://github.com/antoinelame/GazeTracking.git")
    sys.exit(1)
sys.path.insert(0, str(repo))

import cv2
from gaze_tracking import GazeTracking

def open_webcam():
    """Open camera; on macOS use AVFoundation. Use CAMERA_INDEX env to force an index (e.g. 0 or 1)."""
    backend = cv2.CAP_AVFOUNDATION if sys.platform == "darwin" else cv2.CAP_ANY
    try:
        fixed = os.environ.get("CAMERA_INDEX")
        indices = (int(fixed),) if fixed is not None else (0, 1)
    except ValueError:
        indices = (0, 1)
    for index in indices:
        cap = cv2.VideoCapture(index, backend)
        if not cap.isOpened():
            continue
        time.sleep(1.0)
        for _ in range(40):
            cap.read()
        print(f"Using camera index {index}.")
        return cap
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        time.sleep(1.0)
        for _ in range(40):
            cap.read()
        print("Using camera index 0 (default backend).")
    return cap

def main():
    gaze = GazeTracking()
    webcam = open_webcam()

    if not webcam.isOpened():
        print("Could not open webcam.")
        print("  → System Settings → Privacy & Security → Camera → turn ON for Terminal (and Cursor if you run from Cursor).")
        print("  → Quit Zoom, FaceTime, or any app using the camera, then try again.")
        sys.exit(1)

    print("Demo (same as repo example). Press Esc in the window to quit (or Ctrl+C here).")
    print("If the window is black, wait a few seconds or grant camera access and rerun.")
    none_count = 0
    max_none = 30

    while True:
        _, frame = webcam.read()
        if frame is None or frame.size == 0:
            none_count += 1
            if none_count >= max_none:
                break
            cv2.waitKey(1)
            continue
        none_count = 0

        gaze.refresh(frame)
        frame = gaze.annotated_frame()
        text = ""

        if gaze.is_blinking():
            text = "Blinking"
        elif gaze.is_right():
            text = "Looking right"
        elif gaze.is_left():
            text = "Looking left"
        elif gaze.is_center():
            text = "Looking center"

        cv2.putText(frame, text, (90, 60), cv2.FONT_HERSHEY_DUPLEX, 1.6, (147, 58, 31), 2)
        left_pupil = gaze.pupil_left_coords()
        right_pupil = gaze.pupil_right_coords()
        cv2.putText(frame, "Left pupil:  " + str(left_pupil), (90, 130), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
        cv2.putText(frame, "Right pupil: " + str(right_pupil), (90, 165), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)

        cv2.imshow("Demo", frame)

        if cv2.waitKey(1) == 27:
            break

    webcam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
