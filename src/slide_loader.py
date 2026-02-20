import os

def load_slides(folder):
    slides = sorted([
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.startswith("slide-") and f.endswith(".png")
    ])

    if not slides:
        raise Exception("No slides found!")

    return slides
