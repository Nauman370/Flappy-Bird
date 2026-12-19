import pygame
from pygame.locals import *
import random
import math
pygame.init()
screen_widht=800
screen_height=600
pygame.display.set_caption("Flappy Bird")
screen=pygame.display.set_mode((screen_widht,screen_height),RESIZABLE|SCALED)
elevation=screen_height*0.8
clock=pygame.time.Clock()
fps=30
bird_x=85
bird_y=95
pipe_x=100
pipe_y=300
player_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\bird.png").convert_alpha()
player_image_scaled=pygame.transform.scale(player_image,(bird_x,bird_y))
pipe_image=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\pipe.png").convert_alpha()
pipe_image_scaled=pygame.transform.scale(pipe_image,(pipe_x,pipe_y))
pipe_image2=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\pipe2.png").convert_alpha()
pipe_image2_scaled=pygame.transform.scale(pipe_image2,(pipe_x,pipe_y))
background1=pygame.image.load(r"C:\Users\Dell\Documents\GitHub\Flappy-Bird\background.jpg").convert_alpha()
background1_scaled=pygame.transform.scale(background1,(0,0))
game_images={
       "ground":background1_scaled,
       "pipe": pipe_image_scaled,
       "bird":player_image_scaled,
       'pipe2':pipe_image2_scaled,
       
}
font=pygame.font.Font("freesansbold.ttf",55)
menurunning=True
def menu():
       global birdpos_y
       birdpos_x=int(screen_widht/5)
       birdpos_y=int(screen_height/2)
       screen.blit(background1,(0,0))
       screen.blit(game_images["bird"],(birdpos_x,birdpos_y))
       menutext=font.render("Flappy Bird(but blue not yellow)",True,(0,0,255))
       screen.blit(menutext,(400,300))
def pipe():
       limit=screen_height/3
       pipe_height=game_images["pipe"].get_height()
       y2=limit+random.randintint (0,int(screen_height - game_images["ground"].get_height() - 1.2 * limit))
       offset_pipe=screen_widht+10
       y1=pipe_height-y2+limit
       pipe_pos=[
              {'x': offset_pipe, 'y': y1}

              {'x':offset_pipe,'y':y2}

       ]
       return pipe_pos
real_height_bird=birdpos_y+game_images["bird"].get_height()

def game_over():
       if birdpos_y>elevation-25 or birdpos_y<0:
              return True
       elif 
       

bg_widht=(background1.get_width())
tiles=math.ceil(screen_widht/bg_widht)+1
scroll=0
running=True
if __name__=="__main__":
    while running:
            if menurunning==True:
                   menu()
            if menurunning==False:
                   game()
                       
            clock.tick(fps)
            for event in pygame.event.get():   
                    if event.type==pygame.QUIT or event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE:
                                running=False
                    elif event.type==pygame.KEYDOWN:
                          if event.key==pygame.K_f:
                              pygame.display.toggle_fullscreen()
                          if event.key==pygame.K_SPACE or event.key==pygame.K_UP:
                                 menurunning=False
                                 
            pygame.display.update()