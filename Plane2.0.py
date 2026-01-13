from tkinter import *
import math
import random
import time


class plane():
    def __init__(self):
        self.x1 = 20
        self.y1 = 493
        self.speed = 0
        self.orientation = 3
        self.orienboom = 0
        self.gravity = 1
        self.smoke = 0
        self.factory_hp = 100
        self.enfx1 = 400
        self.enfy1 = 485
        self.enf = 0
        self.xbl = 20
        self.ybl = 493
        
        self.xcd1 = random.randint(-50, 500)
        self.ycd1 = random.randint(300, 400)
        
        self.xcd2 = random.randint(-50, 500)
        self.ycd2 = random.randint(150, 200)

        self.xcd3 = random.randint(-50, 500)
        self.ycd3 = random.randint(200, 300)
        

    def calcpos(self):
        self.g = float(self.gravity) - float(self.speed*0.5)

        if self.speed < 0:
            self.speed = 0

        if (self.orientation == 7 or self.orientation == 8 or self.orientation == 9 or self.orientation == 10 or self.orientation == 11) and self.speed > 0:
            speed = 0

        if (self.orientation == 3 or self.orientation == 4 or self.orientation == 5 or self.orientation == 6 or self.orientation == 0 or self.orientation == 1 or self.orientation == 2) and self.speed < 0:
            speed = 0

        #R
        if self.orientation == 3:#0
            self.x1 = self.x1 + self.speed
            self.y1 = self.y1 + self.g + (self.speed/10)

        if self.orientation == 4:#30
            self.x1 = self.x1 + self.speed
            self.y1 = self.y1 + self.g - (self.speed/3)
            
        if self.orientation == 5:#60
            self.x1 = self.x1 + (self.speed/3)
            self.y1 = self.y1 + self.g + (self.speed * math.sin(30))
            
        if self.orientation == 6:#90
            self.y1 = self.y1 + self.g - self.speed

        if self.orientation == 0:#-90
            self.y1 = self.y1 + self.g + self.speed*1.5

        if self.orientation == 1:#-60
            self.x1 = self.x1 + (self.speed/3)
            self.y1 = self.y1 + self.g + self.speed*1.5

        if self.orientation == 2:#-30
            self.x1 = self.x1 + self.speed
            self.y1 = self.y1 + self.g + self.speed



        print("x: %d, y: %d, speed: %d, grav: %f cdx1: %i cdy1: %i" % (self.x1, self.y1, self.speed, self.g, self.xcd1, self.ycd1))
        

        #L
        
        if self.orientation == 7:#60
            self.x1 = self.x1 - (self.speed/3)
            self.y1 = self.y1 + self.g + (self.speed * math.sin(30))

        if self.orientation == 8:#30
            self.x1 = self.x1 - self.speed
            self.y1 = self.y1 + self.g - (self.speed/3)
            
        if self.orientation == 9:#0
            self.x1 = self.x1 - self.speed
            self.y1 = self.y1 + self.g + (self.speed/10)

        if self.orientation == 10:#30
            self.x1 = self.x1 - self.speed
            self.y1 = self.y1 + self.g + self.speed

        if self.orientation == 11:#-60
            self.x1 = self.x1 - (self.speed/3)
            self.y1 = self.y1 + self.g + self.speed*1.5
            
        

        if self.x1 < 10:
            self.x1 = 10

        if self.y1 < 5:
            self.y1 = 5

        if self.x1 > 490:
            self.x1 = 490

        if self.y1 > 493:
            self.y1 = 493

        if self.y1 > 492 and self.speed < 1:
            self.orientation = 3

        if self.speed > 7:
            self.speed = 7
            

        
        

class game():
    def __init__(self):        
        self.plane = plane()
        self.tk = Tk()
        self.canvas = Canvas(self.tk, width=500, height=500)
        self.canvas.pack()
        self.tk.update()
        
        self.image1R = [

            PhotoImage(file='./plane_img/PlaneM1.-90.gif'),#0
            PhotoImage(file='./plane_img/PlaneM1.-60.gif'),#1
            PhotoImage(file='./plane_img/PlaneM1.-30.gif'),#2
            PhotoImage(file='./plane_img/PlaneM1.0.gif'),#3
            PhotoImage(file='./plane_img/PlaneM1.30.gif'),#4
            PhotoImage(file='./plane_img/PlaneM1.60.gif'),#5
            PhotoImage(file='./plane_img/PlaneM1.90.gif'),#6
            PhotoImage(file='./plane_img/PlaneM2.60.gif'),#7
            PhotoImage(file='./plane_img/PlaneM2.30.gif'),#8
            PhotoImage(file='./plane_img/PlaneM2.0.gif'),#9
            PhotoImage(file='./plane_img/PlaneM2.-30.gif'),#10
            PhotoImage(file='./plane_img/PlaneM2.-60.gif')#11
            ]

        self.Boom = [
            PhotoImage(file='./plane_img/boom1.gif'),
            PhotoImage(file='./plane_img/boom2.gif'),
            PhotoImage(file='./plane_img/boom3.gif'),
            PhotoImage(file='./plane_img/boom4.gif'),
            PhotoImage(file='./plane_img/boom4.gif')
            ]


        self.image = self.canvas.create_image(self.plane.x1, self.plane.y1, image=self.image1R[self.plane.orientation])
        
        self.canvas.bind_all('<KeyPress-Down>', self.nose_down)
        self.canvas.bind_all('<KeyPress-Up>', self.nose_up)
        
        self.canvas.bind_all('<KeyPress-Left>', self.speed_down)
        self.canvas.bind_all('<KeyPress-Right>', self.speed_up)

        #self.canvas.bind_all('<space>', self.shooting)

        self.bullet = PhotoImage(file='./plane_img/boom1.gif')

        self.enemy0 = [
            PhotoImage(file='./plane_img/factory.gif'),
            PhotoImage(file='./plane_img/factory_des.gif')
            ]
        
        self.btimage = self.canvas.create_image(self.plane.xbl, self.plane.ybl, image=self.bullet, anchor='center') 


        self.cd3 = PhotoImage(file='./plane_img/cloud3.gif')
        self.cd3image = self.canvas.create_image(self.plane.xcd3, self.plane.ycd3, image=self.cd3, anchor='center')
        self.cd2 = PhotoImage(file='./plane_img/cloud2.gif')
        self.cd2image = self.canvas.create_image(self.plane.xcd2, self.plane.ycd2, image=self.cd2, anchor='center')
        self.cd = PhotoImage(file='./plane_img/cloud.gif')
        self.cdimage = self.canvas.create_image(self.plane.xcd1, self.plane.ycd1, image=self.cd, anchor='center')
        
        self.bs = [
            PhotoImage(file='./plane_img/back_smoke.gif'),
            PhotoImage(file='./plane_img/back_smoke2.gif'),
            PhotoImage(file='./plane_img/back_smoke3.gif')
            ]

        self.bsimag = self.canvas.create_image(self.plane.x1, self.plane.y1, image=self.bs[self.plane.smoke], anchor='center')
        
        

        self.enf_image = self.canvas.create_image(self.plane.enfx1, self.plane.enfy1, image=self.enemy0[self.plane.enf], anchor='center')
        
        self.bg = PhotoImage(file='./plane_img/sky.gif')
        self.bg1 = PhotoImage(file='./plane_img/Ground1.gif')
        self.bg2 = PhotoImage(file='./plane_img/sky-kosmos1.gif')
        w = self.bg.width()
        h = self.bg.height()
        for x in range(0, 5):
            for y in range(0, 1):
                self.canvas.create_image(x * w, y * h, image=self.bg2, anchor='nw')
            for y in range(1, 4):
                self.canvas.create_image(x * w, y * h, image=self.bg, anchor='nw')
            for y in range(4, 5):
                self.canvas.create_image(x * w, y * h, image=self.bg1, anchor='nw')
        self.sprites = []
        self.flying = True

    #def shooting(self, evt):  
        #self.plane.xbl = self.plane.x1
        #self.plane.ybl = self.plane.y1
        #self.canvas.delete(self.btimage)
        #self.btimage = self.canvas.create_image(self.plane.xbl, self.plane.ybl, image=self.bullet, anchor='center') 
        #self.plane.ybl += 3
        #self.plane.xbl += 3
        #print('something')
        

    def cdcalc(self):
        self.plane.xcd1 += 0.5
        if self.plane.xcd1 > 550:
            self.plane.xcd1 = -50
        self.plane.xcd2 += 1.5  
        if self.plane.xcd2 > 550:
            self.plane.xcd2 = -50
        self.plane.xcd3 += 1
        if self.plane.xcd3 > 550:
            self.plane.xcd3 = -50

    

    def ac_ef(self):
        self.canvas.delete(self.enf_image)
        self.plane.factory_hp = 0
        if self.plane.factory_hp == 0:
            self.plane.enf = 1
        self.enf_image = self.canvas.create_image(self.plane.enfx1, self.plane.enfy1, image=self.enemy0[self.plane.enf])
        
        
    def enfactory(self):
        pass

    def backsmoke(self):
        pass

    def boom(self):
        while (self.plane.orientation == 7 or self.plane.orientation == 8 or self.plane.orientation == 10 or\
                    self.plane.orientation == 11 or self.plane.orientation == 6 or self.plane.orientation == 5 or\
                    self.plane.orientation == 4 or self.plane.orientation == 2 or self.plane.orientation == 1 or\
                    self.plane.orientation == 0):
            self.canvas.delete(self.image)       
            self.image = self.canvas.create_image(self.plane.x1, self.plane.y1, image=self.Boom[self.plane.orienboom])
            self.plane.factory_hp = 100
            self.plane.enf = 0
            
            print("boom %d" % self.plane.orienboom)        
            self.plane.orienboom = self.plane.orienboom + 1
            if self.plane.orienboom > 4:
                self.canvas.delete(self.image)
                self.plane.x1 = 20
                self.plane.y2 = 493
                self.plane.speed = 0
                self.plane.orientation = 3
                self.plane.orienboom = 0
            self.tk.update_idletasks()
            self.tk.update()
            time.sleep(0.05)
        
        
    def start(self):
        while 1:
            self.tk.update_idletasks()
            self.tk.update()
            time.sleep(0.02)
            self.canvas.delete(self.image)
            self.image = self.canvas.create_image(self.plane.x1, self.plane.y1, image=self.image1R[self.plane.orientation])

            self.canvas.delete(self.enf_image)                                                                              #Factory
            self.enf_image = self.canvas.create_image(self.plane.enfx1, self.plane.enfy1, image=self.enemy0[self.plane.enf])

            self.canvas.delete(self.cd3image)
            self.cd3image = self.canvas.create_image(self.plane.xcd3, self.plane.ycd3, image=self.cd3, anchor='center')
            self.canvas.delete(self.cd2image)
            self.cd2image = self.canvas.create_image(self.plane.xcd2, self.plane.ycd2, image=self.cd2, anchor='center')
            self.canvas.delete(self.cdimage)
            self.cdimage = self.canvas.create_image(self.plane.xcd1, self.plane.ycd1, image=self.cd, anchor='center')

            self.enfactory()
            self.backsmoke()
            self.plane.calcpos()
            self.cdcalc()
            
            if self.plane.y1 > 491:
                if (self.plane.orientation == 7 or self.plane.orientation == 8 or self.plane.orientation == 10 or\
                    self.plane.orientation == 11 or self.plane.orientation == 6 or self.plane.orientation == 5 or\
                    self.plane.orientation == 4 or self.plane.orientation == 2 or self.plane.orientation == 1 or\
                    self.plane.orientation == 0):
                    self.boom()
                    
                

    def speed_up(self, evt):
        self.plane.speed = self.plane.speed + 1
        
    def speed_down(self, evt):
        self.plane.speed = self.plane.speed - 1

    def nose_up(self, evt):
        if self.plane.y1 < 492:
            self.plane.orientation = self.plane.orientation + 1
            if self.plane.orientation > len(self.image1R) - 1:
                self.plane.orientation = 0
    
    def nose_down(self, evt):
        if self.plane.y1 < 492:
            self.plane.orientation = self.plane.orientation - 1
            if self.plane.orientation < 0:
               self.plane.orientation = len(self.image1R) - 1

        

g = game()
g.start()
