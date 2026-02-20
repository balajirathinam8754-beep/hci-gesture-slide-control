import cv2
import os
import mediapipe as mp
import time

# ------------------------
# Load Slides
# ------------------------
slide_folder = "/home/balaji/Documents"

slides = sorted([
    os.path.join(slide_folder, f)
    for f in os.listdir(slide_folder)
    if f.startswith("slide-") and f.endswith(".png")
])

if len(slides) == 0:
    print("No slides found!")
    exit()

index = 0

# ------------------------
# MediaPipe Setup
# ------------------------
mp_base = mp.tasks.BaseOptions
mp_vision = mp.tasks.vision

model_path = "models/hand_landmarker.task"

base_options = mp_base(model_asset_path=model_path)

options = mp_vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)

landmarker = mp_vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 1.5   # seconds between slide changes


# ------------------------
# Function to Count Fingers
# ------------------------
def count_fingers(landmarks):
    fingers = 0

    # Thumb
    if landmarks[4].x < landmarks[3].x:
        fingers += 1

    # Index
    if landmarks[8].y < landmarks[6].y:
        fingers += 1

    # Middle
    if landmarks[12].y < landmarks[10].y:
        fingers += 1

    # Ring
    if landmarks[16].y < landmarks[14].y:
        fingers += 1

    # Pinky
    if landmarks[20].y < landmarks[18].y:
        fingers += 1

    return fingers


# ------------------------
# Main Loop
# ------------------------
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = landmarker.detect(mp_image)

    # Show slide
    slide_img = cv2.imread(slides[index])
    cv2.namedWindow("Slides", cv2.WINDOW_NORMAL)
    cv2.setWindowProperty("Slides", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.imshow("Slides", slide_img)

    if result.hand_landmarks:
        landmarks = result.hand_landmarks[0]
        fingers = count_fingers(landmarks)

        current_time = time.time()

        # Open Hand → Next Slide
        if fingers == 5 and current_time - last_action_time > cooldown:
            index = min(index + 1, len(slides) - 1)
            last_action_time = current_time

        # Two Fingers → Previous Slide
        elif fingers == 2 and current_time - last_action_time > cooldown:
            index = max(index - 1, 0)
            last_action_time = current_time

        cv2.putText(frame, f"Fingers: {fingers}", (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

