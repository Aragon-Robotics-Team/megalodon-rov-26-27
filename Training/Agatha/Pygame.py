# imports
import pygame
import NavTraining
from time import sleep
pygame.init()
pygame.joystick.init()
# loop for joytick
loop = True
while loop:
    message = []
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            loop = False
    JoystickCount = pygame.joystick.get_count()
    print("joystick count: ", JoystickCount)
    for r in range(JoystickCount):
        joystick = pygame.joystick.Joystick(r)
        joystick.init()
        for a in range(joystick.get_numaxes()):
            print(joystick.get_axis(a))
            message.append(joystick.get_axis(a))
        for m in range(joystick.get_numbuttons()):
            print(joystick.get_button(m))
            message.append(joystick.get_button(m))
# Prints from movement to numbers
    Lx = message[0]
    Ly = message[1]*-1
    Rx = message[3]
    A = message[6]
    B = message[7]
 
    print("mathfunct result: ", NavTraining.mathfunct(Lx, Ly, Rx, A, B))
    sleep(1)
pygame.quit()
