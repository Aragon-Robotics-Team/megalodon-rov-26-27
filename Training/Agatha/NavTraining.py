def Scale_PWM(joystick):
    return (joystick)*400
# mathfunctions created for movement in the thrusters. forward/backward, side-to-side, rotation, up, and down
# Horizontal speed of direction is set to nuetrality
def mathfunct(ly, lx, rx, A, B):
    horizontal_frontleft = 1500
    horizontal_frontright = 1500
    horizontal_backleft = 1500
    horizontal_backright = 1500
    # Forward and Backward Movement on joystick, the thrusters shall correspond with said movement
    horizontal_frontleft += Scale_PWM(ly)
    horizontal_frontright += Scale_PWM(ly)
    horizontal_backleft += Scale_PWM(ly)
    horizontal_backright += Scale_PWM(ly)
    # Side to Side Movement on joystick, the thrusters shall correspond with said directions
    horizontal_frontleft -= Scale_PWM(lx)
    horizontal_frontright -= Scale_PWM(lx)
    horizontal_backleft -= Scale_PWM(lx)
    horizontal_backright -= Scale_PWM(lx)
    # movement for when joystick rotates left or right, the thrusters shall correspond to the rotation
    horizontal_frontleft += Scale_PWM(rx)
    horizontal_frontright -= Scale_PWM(rx) 
    horizontal_backleft  += Scale_PWM(rx)
    horizontal_backright -= Scale_PWM(rx)
    # vertical thrusters are set to nuetrality
    vertical_frontleft = 1500
    vertical_frontright = 1500
    vertical_backleft = 1500
    vertical_backright = 1500
    # If computer checks and confirms that the A button (up) is set to 1 when pressed, the vertical thrusters shall move upward at full power. Vice versa for the B button
    if A==1:
        vertical_frontleft = 1900
        vertical_frontright = 1900
        vertical_backleft = 1900
        vertical_backright = 1900
    if B==1:
        vertical_frontleft = 1100
        vertical_frontright = 1100
        vertical_backleft = 1100
        vertical_backright = 1100

    # if the joystick shall be moved even slightly, the thrusters shall be given no power
    if -0.1 <= ly <= 0.1:
        ly = 0
    if -0.1 <= lx <= 0.1:
        lx = 0
    if -0.1 <= rx <= 0.1:
        rx = 0
    # if the joystick movement gives numbers of power that are over of under the limit, the thrusters shall never exceed to those limits and will instead just be set to either maximum or minimum
    if horizontal_frontleft > 1900:
        horizontal_frontleft = 1900
    if horizontal_frontright > 1900:
        horizontal_frontright = 1900
    if horizontal_backleft > 1900:
        horizontal_backleft = 1900
    if horizontal_backright > 1900:
        horizontal_backright = 1900
    if vertical_frontleft > 1900:
        vertical_frontleft = 1900
    if vertical_frontright > 1900:
        vertical_frontright = 1900
    if vertical_backleft > 1900:
        vertical_backleft = 1900
    if vertical_backright > 1900:
        vertical_backright = 1900
    if horizontal_frontleft < 1100:
        horizontal_frontleft = 1100
    if horizontal_frontright < 1100:
        horizontal_frontright = 1100
    if horizontal_backleft < 1100:
        horizontal_backleft = 1100
    if horizontal_backright < 1100:
        horizontal_backright = 1100
    if vertical_frontleft < 1100:
        vertical_frontleft = 1100
    if vertical_frontright < 1100:
        vertical_frontright = 1100
    if vertical_backleft < 1100:
        vertical_backleft = 1100
    if vertical_backright < 1100:
        vertical_backright = 1100
        # Prints thruster values and the number of power each thruster is given when the joystick is moved and connected to the terminal 
    print(horizontal_frontleft, horizontal_frontright, horizontal_backleft, horizontal_backright)
    print(vertical_frontleft, vertical_frontright, vertical_backleft, vertical_backright)
#mathfunct(0, 0, 1, 0, 0)





