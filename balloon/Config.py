#Game Configuration
#import libraries and modules
import pygame
import random
import time
import sys
from Enemy import*
from Player import*

#Initialisation
pygame.init()
screen_width = 800
screen_height= 600
fps          = 60
caption      = 'Balloon'
screen       = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption(caption)
running      = True


#colors
RECT_COLOR = (255, 0, 0)
P_COLOR    = (66, 135, 245)
white      = (255, 255, 255)
green      = (0, 255, 0)
blue       = (0, 0, 128)
dgreen     = (12, 54, 3)
black      = (0, 0, 0)
orange     = (242, 90, 2)
yellow     = (255, 166, 0)
cyan       = (3, 173, 168)

#time
clock = pygame.time.Clock()
game_start_time = pygame.time.get_ticks()

#Enemy
En_num      = [3,4,5,6,8,9] # Generator number list for randomisation
En_spawn    = random.choice(En_num)
Enxposmin   = 3
Enxposmax   = 700
Enconstypos = 0
Enwidth     = 20
Enheight    = 30
Enemies     = [Enemy(random.choice(range(Enxposmin,Enxposmax)),Enconstypos, Enwidth, Enheight,yellow) for i in range(En_spawn)]


#Player
newplayerwidth  = 50
newplayerheight = 60
new_player      = Player(screen_width/2,520, newplayerwidth, newplayerheight, RECT_COLOR)

#Score
score           =0
scoreposx       =60
scoreposy       =30
fontsize        =32
font            = pygame.font.Font('freesansbold.ttf', fontsize)
text            = font.render('Score:'+ str(score), True, green, blue)
textRect        = text.get_rect()
textRect.center = (scoreposx,scoreposy)






