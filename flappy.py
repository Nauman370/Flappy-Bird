import pygame
from pygame.locals import *
import random
pygame.init()
screen_widht=800
screen_height=600
pygame.display.set_caption("Flappy Bird")
screen=pygame.display.set_mode((screen_widht,screen_height))
elevation=screen_height*0.8
clock=pygame.time.Clock()
fps=30
pipe_x=411
pipe_y=78
pipe_image1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\pipe.png").convert_alpha()
scaled__pipe=pygame.transform.scale(pipe_image1,(pipe_x,pipe_y))
pipe_pos_x=random.randint(0,pipe_x)
def pipe_image():
    screen.blit(scaled__pipe,(pipe_pos_x,399))
pipe_sizex1=411
pipe_sizey1=78
pipe_pos_x2=random.randint(0,pipe_sizex1)
pipe_image2=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\pipe2.png").convert_alpha()
scaled__pipe2=pygame.transform.scale(pipe_image2,(pipe_sizex1,pipe_sizey1))
def pipe_image2():
      screen.blit(scaled__pipe2,(pipe_pos_x2,5))
bird_sizex=85
bird_sizey=85
bird_image1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\bird.png").convert_alpha()
scaled__bird=pygame.transform.scale(bird_image1,(bird_sizex,bird_sizey))    
def bird_image():
    screen.blit(scaled__bird,(100,300))
background1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\background.jpg").convert_alpha()
scaled_background=pygame.transform.scale(background1,(800,600))
def background():
    screen.blit(scaled_background,(0,0))
running=True
if __name__=="__main__":
    while running:
            clock.tick(fps)
            for event in pygame.event.get():   
                    if event.type==pygame.QUIT or event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE:
                                running=False
            background()
            pipe_image()
            pipe_image2()
            bird_image()
            pygame.display.update()