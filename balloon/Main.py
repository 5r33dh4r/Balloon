#This is the game

from Config import*
from Enemy import*
from Mechanics import*
from Player import*

#Game Loop
while running:

    clock.tick(fps) #clock tick fps to 60
    screen.fill(cyan) #fill screen with black
    draw_score()
 
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    new_player.pdraw(screen)
    Pl_move() # call move function for the player
    Spwn_func() # spawn enemies

    
    if coldetect(): #call collision detection
        break

    if running:
        pygame.display.flip() # update display


pygame.quit()