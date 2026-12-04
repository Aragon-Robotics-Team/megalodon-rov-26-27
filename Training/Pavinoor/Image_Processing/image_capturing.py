import cv2
import os

base_path = os.path.dirname(__name__)
print(base_path)

selected_img = cv2.imread(os.path.join(base_path, "man.jpeg"),0)
cv2.imshow('selected image:',selected_img)
cv2.waitKey(0)
cv2.destroyAllWindows()