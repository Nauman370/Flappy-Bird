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
fps=60
def pipe_image():
    pipe_image1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\pipe.png").convert_alpha()
    scaled__pipe=pygame.transform.scale(pipe_image1,(21,32))
    screen.blit(scaled__pipe,(22,55))
def bird_image():
    bird_image1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\bird.png").convert_alpha()
    scaled__bird=pygame.transform.scale(bird_image1,(400,300))
    screen.blit(scaled__bird,(400,300))
def background():
    background1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\background.jpg").convert_alpha()
    scaled_background=pygame.transform.scale(background1,(800,600))
    screen.blit(scaled_background,(0,0))
running=True
while running:
        
        clock.tick(fps)
        if __name__=="__main__":
            for event in pygame.event.get():
                if event.type==pygame.QUIT or event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE:
                            running=False
            background()
            pipe_image()
            bird_image()
        pygame.display.update()