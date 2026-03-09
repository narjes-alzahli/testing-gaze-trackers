#!/usr/bin/env python3
"""
Test script for GazeTracking (https://github.com/antoinelame/GazeTracking).
Uses the laptop webcam to show gaze direction (left / center / right) and blink.
"""
import sys
from pathlib import Path

# Allow importing GazeTracking from the cloned repo
repo = Path(__file__).resolve().parent.parent / "GazeTracking"
if not repo.exists():
    print("GazeTracking repo not found. Run from project root:")
    print("  git clone https://github.com/antoinelame/GazeTracking.git")
    sys.exit(1)
sys.path.insert(0, str(repo))

import os
import time
import cv2
from gaze_tracking import GazeTracking

def _is_black(frame, threshold=10):
    """True if the frame is effectively black (e.g. no camera feed)."""
    if frame is None or frame.size == 0:
        return True
    return frame.mean() < threshold

def open_webcam():
    """Open camera; on macOS use AVFoundation. Use first that opens, with longer warm-up."""
    backend = cv2.CAP_AVFOUNDATION if sys.platform == "darwin" else cv2.CAP_ANY
    for index in (0, 1):
        cap = cv2.VideoCapture(index, backend)
        if not cap.isOpened():
            continue
        time.sleep(1.0)
        for _ in range(40):
            cap.read()
        return cap
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        time.sleep(1.0)
        for _ in range(40):
            cap.read()
    return cap

def main():
    gaze = GazeTracking()
    webcam = open_webcam()

    if not webcam.isOpened():
        print("Could not open webcam.")
        print("  → System Settings → Privacy & Security → Camera → turn ON for Terminal (and Cursor if you run from Cursor).")
        print("  → Quit Zoom, FaceTime, or any app using the camera, then try again.")
        sys.exit(1)

    print("Gaze tracking started. Look at the camera. Press Esc in the window to quit.")
    print("Direction: left / center / right. Blinks are detected.")
    print("If no window appears: run this from the macOS Terminal app (not Cursor), or check behind other windows.")

    window_name = "Gaze test (Python)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.moveWindow(window_name, 80, 80)
    cv2.resizeWindow(window_name, 640, 480)

    none_count = 0
    max_none_before_quit = 30  # ~1 sec of no frames before giving up (keeps camera on through brief dropouts)
    while True:
        _, frame = webcam.read()
        if frame is None or frame.size == 0:
            none_count += 1
            if none_count >= max_none_before_quit:
                break
            cv2.waitKey(1)
            continue
        none_count = 0
        gaze.refresh(frame)

        new_frame = gaze.annotated_frame()
        text = ""

        if gaze.is_blinking():
            text = "Blinking"
        elif gaze.is_right():
            text = "Looking right"
        elif gaze.is_left():
            text = "Looking left"
        elif gaze.is_center():
            text = "Looking center"

        cv2.putText(
            new_frame, text, (60, 60),
            cv2.FONT_HERSHEY_DUPLEX, 1.5, (0, 255, 0), 2
        )
        cv2.imshow(window_name, new_frame)

        if cv2.waitKey(1) == 27:
            break

    webcam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
