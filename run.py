from config import SLIDE_FOLDER, MODEL_PATH, COOLDOWN
from src.camera import init_camera
from src.slide_loader import load_slides
from src.detector import init_hand_detector
from src.controller import SlideController

def main():
    slides = load_slides(SLIDE_FOLDER)
    cap = init_camera()
    detector = init_hand_detector(MODEL_PATH)

    controller = SlideController(cap, detector, slides, COOLDOWN)
    controller.run()

if __name__ == "__main__":
    main()
