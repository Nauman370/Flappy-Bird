import pygame
from pygame.locals import *
import random
pygame.init()
screen_widht=800
screen_height=600
pygame.display.set_caption("Flappy Bird")
screen=pygame.display.set_mode((screen_widht,screen_height))
elevation=screen_height*0.8
fps=60
rand_pipe_w=random.randint(0,800-screen_widht)
rand_pipe_h=random.randint(0,600-screen_height)
def pipe_image():
    pipe_image1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\pipe.png").convert_alpha()
    scaled__pipe=pygame.transform.scale(pipe_image1,(rand_pipe_w,rand_pipe_h))
    screen.blit(scaled__pipe,(rand_pipe_w,rand_pipe_h))
def bird_image():
    bird_image1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\bird.png").convert_alpha()
    scaled__bird=pygame.transform.scale(bird_image1,(400,300))
    screen.blit(scaled__bird,(400,300))
def background():
    background1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\background.jpg").convert_alpha()
    scaled_background=pygame.transform.scale(background1,(800,600))
    screen.blit(scaled_background,(800,600))
while True:
        if __name__=="__main__":
            running=True
            for event in pygame.event.get():
                if event.type==pygame.KEYDOWN:
                        if event.key==pygame.K_ESCAPE:
                            running=False
            background()
            pipe_image()
            bird_image()
        