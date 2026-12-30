# Camera library is opened
import cv2
import os
# File is saved into base path for later use
base_path = os.path.dirname(__file__)

# image_Colored = cv2.imread("C:/Users/Wobbl/Documents/Github/megalodon-rov-26-27/Training/Agatha/cat_Painting.jpeg" , 1)
# Image read w/ color
image_Colored = cv2.imread(os.path.join(base_path, "cat_Painting.jpeg") , 1)
# image is presented and labeled as "Colored Image"
cv2.imshow("Colored Image" , image_Colored)
# No specific key is given to press, therefore any key works; 0 means no loop is needed
cv2.waitKey(0)
# All windows are destroyed
cv2.destroyAllWindows()
# Image that was shown gets saved as a new image
cv2.imwrite("C:/Users/Wobbl/Documents/Github/megalodon-rov-26-27/Training/Agatha/cat_Painting2.jpeg" , image_Colored)


