import cv2

def show_grid(step=50):
    img_path = "Normal-Billet-Length.jpg"
    frame = cv2.imread(img_path)
    if frame is None:
        raise FileNotFoundError(f"Could not load image at: {img_path}")

    h, w = frame.shape[:2]
    for x in range(0, w, step):
        cv2.line(frame, (x, 0), (x, h), (255, 255, 255), 1)
        cv2.putText(frame, str(x), (x + 2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
    for y in range(0, h, step):
        cv2.line(frame, (0, y), (w, y), (255, 255, 255), 1)
        cv2.putText(frame, str(y), (2, y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
    show_frame_in_notebook(frame, (12, 12))

show_grid()