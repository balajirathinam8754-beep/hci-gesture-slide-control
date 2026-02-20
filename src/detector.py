import mediapipe as mp

def init_hand_detector(model_path):
    mp_base = mp.tasks.BaseOptions
    mp_vision = mp.tasks.vision

    base_options = mp_base(model_asset_path=model_path)

    options = mp_vision.HandLandmarkerOptions(
        base_options=base_options,
        num_hands=1
    )

    return mp_vision.HandLandmarker.create_from_options(options)
