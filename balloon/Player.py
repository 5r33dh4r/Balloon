import pygame

#Player Blueprint

class Player:

    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.rect.x = x
        self.rect.y = y
        self.speed = 3
        self.image = pygame.image.load("balloon.png")
        self.image = pygame.transform.scale(self.image, (width, height))


    def pdraw(self, surface): #Draw player Sprite

        surface.blit(self.image, self.rect)


#movement blueprint
    def left(self):

        self.rect.x = self.rect.x - self.speed


    def right(self):

        self.rect.x = self.rect.x + self.speed