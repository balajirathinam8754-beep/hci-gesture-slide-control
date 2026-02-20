def count_fingers(landmarks):
    fingers = 0

    if landmarks[4].x < landmarks[3].x:
        fingers += 1
    if landmarks[8].y < landmarks[6].y:
        fingers += 1
    if landmarks[12].y < landmarks[10].y:
        fingers += 1
    if landmarks[16].y < landmarks[14].y:
        fingers += 1
    if landmarks[20].y < landmarks[18].y:
        fingers += 1

    return fingers

