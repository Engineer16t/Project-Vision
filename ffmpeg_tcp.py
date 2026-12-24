'''start process
1. mediaMTX
2. run command
3. player to run it '''

'''vidoe streaming  = ffmpeg -re -i D05_7_20240529132053_discarded_billet.mp4 -c copy -f rtsp rtsp://localhost:8554/discard.sdp
'''

import cv2

rtsp_url = "rtsp://localhost:8554/discard.sdp" # currently not using it
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error opening it only ")
    exit()
while True:
    ret, frame = cap.read()
    if not ret:
        print("can't grab frames")
        break
    frame = cv2.resize(frame,(640,480))
    cv2.imshow("RTSP STREAM:", frame)
    if cv2.waitKey(30) & 0xff == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()