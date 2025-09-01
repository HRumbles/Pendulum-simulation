#Pendulum simulation code
import math
import shapes

#pygame from here
import pygame

#pygame setup
pygame.init()
screen = pygame.display.set_mode((1600, 900))
screen_rect = screen.get_rect()
clock = pygame.time.Clock()
running = True


#setup constants
#------------------------------
gravity = 1


#setup variables
#---------------------------------
mousepos = (0, 0)
height = 0
angle = 0
oldangle = 0
rotate = 0

direction = False
first = True
cw = False


#setup objects
#----------------------------
circle = shapes.circle(500, 500, 0, 0, 10, 0, 0, "red", 40)


#setup vectors
#---------------------------------
vec1 = pygame.math.Vector2(0, 200)


#game loop
#-------------------------------------------
while running:
    #quit condition
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    #clear last frame
    screen.fill("black")


    #RENDER GAME HERE
    #----------------------------------------
    #get mouse position
    mousepos = pygame.mouse.get_pos()


    #calculate circle angle
    angle = circle.calcang(mousepos, angle)


    #calculate direction
    direction = circle.calcdir(angle, oldangle, first, cw)
    first = False
    oldangle = angle


    #calculate velocity
    rotate = circle.calcvel(gravity, angle, mousepos, direction, rotate)


    #calculate circle position
    vec1 = circle.calcpos(mousepos, angle, vec1, rotate)


    #draw circle
    dr_circle = pygame.draw.circle(screen, circle.colour, (circle.posx, circle.posy), circle.radius)


    #draw line
    line = pygame.draw.line(screen, "red", mousepos, (circle.posx, circle.posy), 2)


    #print testing
    #print(cw)


    #flip() shows work on screen
    pygame.display.flip()


    #set fps
    clock.tick(60)


pygame.quit()