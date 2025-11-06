import cv2
import time
import threading
import os
from collections import deque

# Configuration
FPS = 30
SECONDS_TO_BUFFER = 30
TOTAL_FRAMES = FPS * SECONDS_TO_BUFFER
SAVE_FOLDER = "saved_frames"

# Create folder if not exist
os.makedirs(SAVE_FOLDER, exist_ok=True)

# RAM buffer to store compressed JPEGs
frame_buffer = deque(maxlen=TOTAL_FRAMES)
stop_capture = threading.Event()

def capture_frames():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FPS, FPS)
    print("[INFO] Camera opened. Capturing frames...")

    while not stop_capture.is_set():
        ret, frame = cap.read()
        if not ret:
            continue

        # Compress to JPEG (to reduce RAM usage)
        success, encoded = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 85])
        if success:
            timestamp = time.time()
            frame_buffer.append((timestamp, encoded.tobytes()))

        # Optional: show preview
        cv2.imshow("Live Feed", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            stop_capture.set()

    cap.release()
    cv2.destroyAllWindows()
    print("[INFO] Stopped capturing.")

def save_frames():
    print("[INFO] Waiting 30 seconds to save frames...")
    time.sleep(SECONDS_TO_BUFFER)
    
    print(f"[INFO] Saving {len(frame_buffer)} frames to SSD...")
    for i, (ts, data) in enumerate(frame_buffer):
        filename = os.path.join(SAVE_FOLDER, f"frame_{i}_{int(ts)}.jpg")
        with open(filename, 'wb') as f:
            f.write(data)

    print("[INFO] Saved all frames to disk.")

if __name__ == "__main__":
    # Start capture in a separate thread
    capture_thread = threading.Thread(target=capture_frames)
    capture_thread.start()

    # Save after 30 seconds
    save_frames()

    # Wait for capture thread to finish (after 'q' is pressed)
    capture_thread.join()
    print("[DONE]")
