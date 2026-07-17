import sys
import os
import threading
import subprocess
import cv2

project_root = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(project_root)

assistant_ready = False


# ======================================
# LOAD BACKEND
# ======================================

def load_backend():

    global assistant_ready

    print("🧠 Loading Neuro Backend...")

    from core.bootstrap import assistant

    assistant_ready = True

    print("✅ Backend Ready")


threading.Thread(
    target=load_backend,
    daemon=True
).start()


# ======================================
# VIDEO
# ======================================

video_path = os.path.join(
    project_root,
    "assets",
    "intro.mp4"
)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():

    print("❌ intro.mp4 not found.")

    exit()


fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 1:
    fps = 60

frame_delay = int(1000 / fps)

cv2.namedWindow(
    "NeuroCoreAI",
    cv2.WND_PROP_FULLSCREEN
)

cv2.setWindowProperty(
    "NeuroCoreAI",
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

last_frame = None
video_finished = False


# ======================================
# PLAY
# ======================================

while True:

    if not video_finished:

        ret, frame = cap.read()

        if ret:

            last_frame = frame

            cv2.imshow(
                "NeuroCoreAI",
                frame
            )

        else:

            video_finished = True

            cap.release()

    else:

        if last_frame is not None:

            frame = last_frame.copy()

            if not assistant_ready:

                cv2.putText(
                    frame,
                    "Loading Neuro...",
                    (40, frame.shape[0]-50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,255),
                    2,
                    cv2.LINE_AA
                )

            cv2.imshow(
                "NeuroCoreAI",
                frame
            )

        if assistant_ready:
            break

    if cv2.waitKey(frame_delay) & 0xFF == 27:
        break


cv2.destroyAllWindows()


# ======================================
# OPEN UI
# ======================================

subprocess.Popen([
    sys.executable,
    os.path.join(
        project_root,
        "ui",
        "neuro_app.py"
    )
])