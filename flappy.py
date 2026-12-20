import pygame
from pygame.locals import *
import random
import math
import os
import sys

def resource_path(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "assets", name)

pygame.init()
screen_widht=800
screen_height=600
pygame.display.set_caption("Flappy Bird")
screen=pygame.display.set_mode((screen_widht,screen_height),RESIZABLE|SCALED)
elevation=screen_height*0.8
clock=pygame.time.Clock()
running=True
bird_flapping=False
fps=30
bird_x=85
bird_y=95
pipe_x=100
pipe_y=300
player_image=pygame.image.load(resource_path("bird.png")).convert_alpha()
player_image_scaled=pygame.transform.scale(player_image,(bird_x,bird_y))
pipe_image=pygame.image.load(resource_path("pipe.png")).convert_alpha()
pipe_image_scaled=pygame.transform.scale(pipe_image,(pipe_x,pipe_y))
pipe_image2=pygame.image.load(resource_path("pipe2.png")).convert_alpha()
pipe_image2_scaled=pygame.transform.scale(pipe_image2,(pipe_x,pipe_y))
background1=pygame.image.load(resource_path("background.jpg")).convert_alpha()
background1_scaled=pygame.transform.scale(background1,(0,0))
menu_background=pygame.image.load(resource_path("backgroundmenu.jpg")).convert_alpha()
menu_backgroundscaled=pygame.transform.scale(menu_background,(800,600))
game_images={
       "ground":background1_scaled,
       "pipe": pipe_image_scaled,
       "bird":player_image_scaled,
       'pipe2':pipe_image2_scaled,
       "menu" : menu_backgroundscaled      
}
font=pygame.font.Font("freesansbold.ttf",25)
menurunning=True
dead=False
scroll=0
bg_widht=(background1.get_width())
tiles=math.ceil(screen_widht/bg_widht)+1
fontover=pygame.font.Font("freesansbold.ttf",31)
birdpos_x=[]
birdpos_y=[]
down_pipe=[]
up_pipe=[]
def menu():
       global birdpos_x, birdpos_y
       birdpos_x=int(screen_widht/5)
       birdpos_y=int(screen_height/8)
       screen.blit(menu_backgroundscaled,(0,0))
       screen.blit(game_images["bird"],(birdpos_x,birdpos_y))
       menutext=font.render("Flappy Bird",True,(123,1,255))
       screen.blit(menutext,(320,200))
       gametext=font.render("Press Enter to play",True,(212,255,1))
       screen.blit(gametext,(310,270))

def screen_over():
       overtext=fontover.render("You Died :(",True,(255,1,1))
       screen.blit(menu_backgroundscaled,(0,0))
       screen.blit(overtext,(200,200))
       text=fontover.render("press R to go to menu",True,(125,135,121))
       screen.blit(text,(200,300))
def pipe():
       global pipe_pos
       gap = 180
       pipe_height = game_images["pipe"].get_height()
       y2 = random.randint(220, int(screen_height - 120))
       y1 = y2 - gap - pipe_height
       offset_pipe = screen_widht + 10
       pipe_pos = [
              {'x': offset_pipe, 'y': y1},
              {'x': offset_pipe, 'y': y2}
       ]
       return pipe_pos

def reset():
       global score,vertical,horizontal,down_pipe,up_pipe,bird_velocity_y
       dead=False
       score=0
       vertical=int(screen_height/5)
       horizontal=int(screen_widht/2)
       first_pipe=pipe()
       second_pipe=pipe()
       down_pipe=[
              {
                     "x":screen_widht+100,
                     "y":first_pipe[1] ['y']},
              {      "x":screen_widht+200,
                     "y":second_pipe[1]['y']}
       ]
       up_pipe=[

              { 
                     "x":screen_widht+100,
                     "y":first_pipe[0] ['y']},
              {      "x":screen_widht+200,
                     "y":second_pipe[0]['y']}
              ]
       bird_velocity_y=-9
       
def game():
       global dead, vertical,birdgravity, bird_max_velocity,bird_velocity_y,bird_flapping, bird_min_velocity,scroll,down_pipe,up_pipe,score,horizontal,ground,pipevelocity
       ground=0
       pipevelocity=-4
       bird_max_velocity=10
       bird_min_velocity=8
       birdgravity=1
       for i in range(0,tiles):
              screen.blit(background1,(i*bg_widht+scroll,0))
       scroll-=5
       if abs(scroll)>=bg_widht:
              scroll=0
       for p1,p2 in zip(up_pipe,down_pipe):
              p1['x']+=pipevelocity
              p2['x']+=pipevelocity

              screen.blit(game_images["pipe"],(p1["x"],p1["y"]))
              screen.blit(game_images["pipe2"],(p2["x"],p2["y"]))

       if 0 < up_pipe[0]['x'] < 5:
              newpipe = pipe()
              up_pipe.append(newpipe[0])
              down_pipe.append(newpipe[1])
       vertical += bird_velocity_y
       screen.blit(game_images["bird"], (horizontal, vertical))
       if up_pipe[0]['x'] < -game_images["pipe"].get_width():
              up_pipe.pop(0)
              down_pipe.pop(0)
       if bird_flapping==True:
              bird_flapping_velocity=-8
              if vertical>0:
                     bird_velocity_y=bird_flapping_velocity
       elif bird_velocity_y<bird_max_velocity:       
              bird_velocity_y+=birdgravity
       bird_flapping=False  
       def gameover(vertical, horizontal, down_pipe, up_pipe):
              if vertical > elevation + 25 or vertical < 0:
                     return True

              pipe_w = game_images['pipe'].get_width()
              pipe_h = game_images['pipe'].get_height()
              bird_w = game_images['bird'].get_width()
              bird_h = game_images['bird'].get_height()
              bird_rect = pygame.Rect(horizontal, vertical, bird_w, bird_h).inflate(-55, -55)
              for p in up_pipe:
                     top_rect = pygame.Rect(p['x'], p['y'], pipe_w, pipe_h).inflate(-15, -10)
                     if bird_rect.colliderect(top_rect):
                            return True
              for p in down_pipe:
                     bottom_rect = pygame.Rect(p['x'], p['y'], pipe_w, pipe_h).inflate(-15, -10)
                     if bird_rect.colliderect(bottom_rect):
                            return True
              return False
       if gameover(vertical, horizontal, down_pipe, up_pipe):
              dead=True
       birdcenter = horizontal + game_images["bird"].get_width() / 2
       for p in up_pipe:
              pipecenter = p["x"] + game_images["pipe"].get_width() / 2
              if pipecenter <= birdcenter < pipecenter + 4:
                     score += 1
       scorefont = pygame.font.Font("freesansbold.ttf", 21)
       scoretext = scorefont.render(f"score:{score}", True, (255, 255, 255))
       screen.blit(scoretext, (580, 25))
       if bird_velocity_y<bird_max_velocity and bird_flapping is False:
              bird_velocity_y+=birdgravity
while running:
            
            if menurunning==True:
                   menu()
            elif dead==True:
                   screen_over()
            else:
                   game()
                       
            clock.tick(fps)
            for event in pygame.event.get():   
                    if event.type==pygame.QUIT or event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE:
                                running=False
                    elif event.type==pygame.KEYDOWN:
                          if event.key==pygame.K_f:
                              pygame.display.toggle_fullscreen()
                          if event.key==pygame.K_SPACE or event.key==pygame.K_UP:
                                 bird_flapping=True
                          if event.key==pygame.K_RETURN and menurunning is True:
                                 reset()
                                 menurunning=False
                          if event.key==pygame.K_r:
                                dead=False
                                menurunning=True
            pygame.display.update()