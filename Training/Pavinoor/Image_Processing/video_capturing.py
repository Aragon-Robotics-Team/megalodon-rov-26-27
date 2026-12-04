import cv2
import os

cam = cv2.VideoCapture(0)

width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

base_path = os.path.dirname(__file__)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
result = cv2.VideoWriter(os.path.join(base_path,'vid.mp4'), fourcc, 20.0, (width, height))

while True:
    ret, frame = cam.read()
    result.write(frame)
    pressed_key = cv2.waitKey(1)
    cv2.imshow('Camera', frame)
    if pressed_key == ord('q'):
        break
    if pressed_key == ord('s'):
        cv2.imwrite(os.path.join(base_path,'snapshot.jpg'), frame)


cam.release()
result.release()
cv2.destroyAllWindows()