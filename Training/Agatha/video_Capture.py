import cv2
import os 
# Default camera setting is initiated
camera = cv2.VideoCapture(0)
# Default width and height of video is initiated
frame_Width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_Height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
# The file type for the output video is declared
file_Type = cv2.VideoWriter_fourcc(*'MJPG')
# The output video and how many frames it will run per second once the code runs
framerate_Output = cv2.VideoWriter('output.mp4', file_Type, 20.0, (frame_Width, frame_Height))

while True:
    ret, frame = camera.read()
    # Results of frame output once code is run 
    framerate_Output.write(frame)
    # Show the frame(s) that has been captured
    cv2.imshow('Camera', frame)
    # Loop will finish once "q" is pressed
    if cv2.waitKey(1) == ord('q'):
        break
    # Otherwise if "s" is pressed, a colored screenshot from the video shall be taken and saved
    elif cv2.waitKey(1) == ord('s'):
        # File is saved into the base path for later use
        base_path = os.path.dirname(__file__)
        # Image is simply written as "Colored Image when displayed"
        cv2.imshow("Colored Image" , frame)
        # No specific key is needed to be pressed
        cv2.waitKey(0)
        # Window exists once any key is pressed
        cv2.destroyAllWindows()
        # Image file is labeled as "Agatha.jpeg" when displayed
        cv2.imwrite('Agatha.jpeg', frame)
# Once loop ends, video and window shuts down
camera.release()
framerate_Output.release()
cv2.destroyAllWindows()
