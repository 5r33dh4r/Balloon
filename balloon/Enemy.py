import pygame
import random

acceleration = [2, 3, 4, 6] 
boost_choices = [1, 3, 4]
enable_boost_choices = [0, 1]

class Enemy:
    def __init__(self, x, y, width, height, color):

        self.rect   = pygame.Rect(x, y, width, height)
        self.color  = color
        self.rect.x = x
        self.rect.y = y
        self.speed  = random.choice(acceleration)        
        self.boost_value = random.choice(boost_choices)
        self.boost_status = random.choice(enable_boost_choices)
        self.last_timer_reset = pygame.time.get_ticks() #previous time
        self.image = pygame.image.load("bullet.png")
        self.image = pygame.transform.scale(self.image, (width, height))

    def draw(self, surface): 
        surface.blit(self.image, self.rect)

    def bcheck(self):
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_timer_reset >= 10000: # check if 10s passed plug in boost value and randomize
            self.boost_status = random.choice(enable_boost_choices)
            self.boost_value = random.choice(boost_choices)
            
            self.last_timer_reset = current_time # reset timer 
            print(f"Enemy at X:{self.rect.x} updated boost_status to {self.boost_status}")

        if self.boost_status == 1: #check for boost
            return True
        return False

    def gravity(self): 
        if self.bcheck(): #if boost is enabled at the time
            self.rect.y += self.speed * self.boost_value
        else:
            self.rect.y += self.speed #blocks move at regualr speed

    def ycheck(self): #check y position for trigger
        if self.rect.y >= 550:
            return True