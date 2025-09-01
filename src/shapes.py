import math
import pygame

class circle:
    def __init__(self, posx, posy, velx, vely, mass, gpe, ke, colour, radius):
        self.posx = posx
        self.posy = posy
        self.velx = velx
        self.vely = vely
        self.mass = mass
        self.gpe = gpe
        self.ke = ke
        self.colour = colour
        self.radius = radius

    def calcang(self, mousepos, angle):
        if self.posx > mousepos[0] and self.posy > mousepos[1]:
            angle = math.degrees(math.atan((self.posx-mousepos[0])/(self.posy-mousepos[1])))
        elif self.posx < mousepos[0] and self.posy > mousepos[1]:
            angle = 360 + math.degrees(math.atan((self.posx-mousepos[0])/(self.posy-mousepos[1])))
        elif self.posx < mousepos[0] and self.posy < mousepos[1]:
            angle = 180 + math.degrees(math.atan((self.posx-mousepos[0])/(self.posy-mousepos[1])))
        elif self.posx > mousepos[0] and self.posy < mousepos[1]:
            angle = 180 + math.degrees(math.atan((self.posx-mousepos[0])/(self.posy-mousepos[1])))
        return angle
    
    def calcvel(self, gravity, angle, mousepos, cw, rotate):
        accx = (gravity * abs(math.cos(math.radians(angle))))
        accy = (gravity * abs(math.sin(math.radians(angle))))

        posxtemp = self.posx
        posytemp = self.posy
        

        if self.posx > mousepos[0]:
            rotate += accy
        elif self.posx < mousepos[0]:
            rotate -= accy
        return rotate

    def calcpos(self, mousepos, angle, vector, rotate):
        vector = vector.rotate(rotate)
        self.posx = mousepos[0] + vector[0]
        self.posy = mousepos[1] + vector[1]
        
        angle = circle.calcang(self, mousepos, angle)

        '''
        if math.sqrt(((mousepos[0]-self.posx)*(mousepos[0]-self.posx))+((mousepos[1]-self.posy)*(mousepos[1]-self.posy))) != 200:
            self.posx = mousepos[0] + (200 * math.sin(math.radians(angle)))
            self.posy = mousepos[1] + (200 * math.sin(math.radians(90 - angle)))
        '''
        return vector
        
    def calcdir(self, angle, oldangle, first, cw):
        if first == False:
            if angle < oldangle or angle > (oldangle + 300):
                cw = True
            else:
                cw = False
        return cw