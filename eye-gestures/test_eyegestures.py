#!/usr/bin/env python3
"""
Minimal test for EyeGestures (PyPI: eyeGestures).
Run from project root: python eye-gestures/test_eyegestures.py [camera_index]
Press Esc to quit.

If it uses your iPhone (Continuity Camera) instead of the laptop camera, run:
  python eye-gestures/test_eyegestures.py 1
(Index 0 = often iPhone on Mac, 1 = built-in FaceTime camera.)
"""
import sys
import os

try:
    from eyeGestures.utils import VideoCapture
    from eyeGestures import EyeGestures_v3
except ImportError as e:
    print("Install EyeGestures first: pip install eyeGestures", file=sys.stderr)
    sys.exit(1)

try:
    import cv2
    import numpy as np
except ImportError:
    print("Install OpenCV: pip install opencv-python", file=sys.stderr)
    sys.exit(1)


def main():
    camera_index = 1  # default: built-in laptop camera (0 is often iPhone on Mac)
    if len(sys.argv) > 1:
        if sys.argv[1] in ("-h", "--help"):
            print("Usage: python eye-gestures/test_eyegestures.py [camera_index]")
            print("  camera_index: 0 = first camera (often iPhone), 1 = second (often laptop). Default: 1")
            sys.exit(0)
        try:
            camera_index = int(sys.argv[1])
        except ValueError:
            print("Camera index must be a number (e.g. 0 or 1).", file=sys.stderr)
            sys.exit(1)
    print("Starting EyeGestures test (camera %d)..." % camera_index, flush=True)
    print("Loading EyeGestures engine (may take a few seconds)...", flush=True)
    gestures = EyeGestures_v3()
    print("Opening camera %d..." % camera_index, flush=True)
    cap = VideoCapture(camera_index)
    calibrate = True
    screen_width = 640
    screen_height = 480

    # Create and position window immediately so it’s visible on macOS (not hidden or on another Space)
    window_name = "EyeGestures test"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.moveWindow(window_name, 80, 80)
    # Show a placeholder so the window appears before the first frame
    placeholder = np.zeros((480, 640, 3), dtype=np.uint8)
    placeholder[:] = (40, 40, 40)
    cv2.putText(placeholder, "Starting camera...", (180, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.imshow(window_name, placeholder)
    cv2.waitKey(100)

    print("Camera OK. A window titled 'EyeGestures test' should be visible.", flush=True)
    print("  If you don't see it: click 'Python' in the Dock, or use Mission Control (swipe up) to find it.", flush=True)
    print("  Press Esc in the window to quit.", flush=True)

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Could not read frame; exiting.", file=sys.stderr)
            break
        frame_count += 1
        if frame_count == 1:
            print("First frame received; window should be visible.", flush=True)

        try:
            event, _ = gestures.step(
                frame,
                calibrate,
                screen_width,
                screen_height,
                context="test",
            )
        except (TypeError, IndexError, AttributeError):
            # No face detected yet (e.g. first frames or bad angle); skip this frame
            event = None

        display = frame.copy()
        if event:
            x, y = int(event.point[0]), int(event.point[1])
            cv2.circle(display, (x, y), 12, (0, 255, 0), 2)
            cv2.putText(
                display,
                f"Gaze: ({x},{y})" + (" [fixation]" if getattr(event, "fixation", False) else ""),
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
            )
        else:
            cv2.putText(
                display,
                "Face not detected – look at the camera",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 165, 255),
                2,
            )

        cv2.imshow(window_name, display)
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # Esc
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Done.", flush=True)


if __name__ == "__main__":
    main()
