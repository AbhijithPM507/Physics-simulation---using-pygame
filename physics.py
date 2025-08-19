import pygame
import math

pygame.init()
HEIGHT=600
WIDTH=800
screen=pygame.display.set_mode([WIDTH,HEIGHT])

fps=60
timer=pygame.time.Clock()

wall_thickness=10
gravity=0.5
bounce_stop=0.3

mouse_trajectory=[]

class Ball:
    def __init__(self,x,y,mass,id,retention,color,x_speed,y_speed,radius,friction):
        self.x=x
        self.y=y
        self.mass=mass
        self.id=id
        self.retention=retention
        self.color=color
        self.x_speed=x_speed
        self.y_speed=y_speed
        self.radius=radius
        self.selected=False
        self.friction=friction
        
    def draw(self):
        self.circle=pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)

    def check_gravity(self):
        if not self.selected:
            if self.y < HEIGHT - self.radius - (wall_thickness/2):
                self.y_speed+=gravity
            else:
                if self.y_speed > bounce_stop:
                    self.y_speed=self.y_speed*(-1)*self.retention
                else:
                    if abs(self.y_speed) <= bounce_stop:
                        self.y_speed=0
            if self.x < self.radius + (wall_thickness/2) and self.x_speed < 0 or (self.x > WIDTH-self.radius-(wall_thickness/2) and self.x_speed>0):
                self.x_speed *= -1 * self.retention
                if abs(self.x_speed) < bounce_stop:
                    self.x_speed=0
            if self.y_speed==0 and self.x_speed != 0:
                if self.x_speed > 0:
                    self.x_speed-=self.friction
                else:
                    self.x_speed+=self.friction
        else:
            self.x_speed=x_push
            self.y_speed=y_push
        return self.y_speed
    
    def update_pos(self,mouse):
        if not self.selected:
            self.x+=self.x_speed
            self.y+=self.y_speed
        else:
            self.x=mouse[0]
            self.y=mouse[1]
            
        
    def check_select(self,pos):
        self.selected=False
        if self.circle.collidepoint(pos):
            self.selected=True
        return self.selected




ball1=Ball(200,50,40,1,0.9,'blue',0,0,40,0.01)
ball2=Ball(400,100,60,2,0.9,'green',0,0,50,0.02)
balls=[ball1,ball2]

def draw_walls():
    top=pygame.draw.line(screen,'white',(0,0),(WIDTH,0),wall_thickness)
    bottom=pygame.draw.line(screen,'white',(0,HEIGHT),(WIDTH,HEIGHT),wall_thickness)
    right=pygame.draw.line(screen,'white',(WIDTH,0),(WIDTH,HEIGHT),wall_thickness)
    left=pygame.draw.line(screen,'white',(0,0),(0,HEIGHT),wall_thickness)
    walls=[left,right,top,bottom]
    return walls

def calc_motion():
    x_speed=0
    y_speed=0
    if len(mouse_trajectory) > 10:
        x_speed=(mouse_trajectory[-1][0] - mouse_trajectory[0][0]) / len(mouse_trajectory)
        y_speed=(mouse_trajectory[-1][1] - mouse_trajectory[0][1]) / len(mouse_trajectory)
    return x_speed,y_speed

def check_collision(ball1,ball2):
    distance=math.hypot(ball1.x-ball2.x,ball1.y-ball2.y)
    sum_radius=ball1.radius+ball2.radius
    
    if distance<sum_radius:
        overlap=0.5 * (sum_radius -distance + 1)
        angle=math.atan2(ball2.y-ball1.y,ball2.x-ball1.x)
        ball1.x-=math.cos(angle) * overlap
        ball1.y-=math.sin(angle) * overlap
        ball2.x+=math.cos(angle) * overlap
        ball2.y-=math.sin(angle) * overlap
        
        m1=ball1.mass
        m2=ball2.mass
        
        v1x=ball1.x_speed
        v2x=ball2.x_speed
        v1y=ball1.y_speed
        v2y=ball2.y_speed
        
        ball1.x_speed= ((m1-m2)/(m1+m2)) * v1x + ((2*m2)/(m1+m2)) * v2x
        ball2.x_speed= ((2 * m1)/(m1+m2)) * v1x + ((m2-m1)/(m1+m2)) * v2x
        ball1.y_speed= ((m1-m2)/(m1+m2)) * v1y + ((2*m2)/(m1+m2)) * v2y
        ball2.y_speed= ((2 * m1)/(m1+m2)) * v1y + ((m2-m1)/(m1+m2)) * v2y
        
        damping = 0.98
        ball1.x_speed *= damping
        ball1.y_speed *= damping
        ball2.x_speed *= damping
        ball2.y_speed *= damping

        

run=True
while run:
    timer.tick(fps)
    screen.fill('black')
    walls=draw_walls()
    mouse_coord=pygame.mouse.get_pos()
    mouse_trajectory.append(mouse_coord)
    if len(mouse_trajectory) > 30:
        mouse_trajectory.pop(0)
    x_push,y_push=calc_motion() 
    
    ball1.draw()
    ball2.draw()
    ball1.y_speed=ball1.check_gravity()
    ball2.y_speed=ball2.check_gravity()
    ball1.update_pos(mouse_coord)
    ball2.update_pos(mouse_coord)
    check_collision(ball1,ball2)
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                    if ball1.check_select(event.pos) or ball2.check_select(event.pos):
                        active_select=True
        
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                active_select=False
                for i in balls:
                    i.check_select((-1000,-1000))
             
        
    pygame.display.flip()
pygame.quit()