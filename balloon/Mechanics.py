from Config import *
from Enemy import *
from Player import*
from soundplayer import*



def Spwn_func():
    if pygame.time.get_ticks() - game_start_time < 3000:
        draw_wavetime()
        return
        
    for enemy_item in Enemies[:]:
        enemy_item.gravity()
        enemy_item.draw(screen)
        
        if enemy_item.ycheck(): 
            global score
            playsnd_point()
            new_enemy = Enemy(random.choice(range(5, 700)),0, Enwidth,Enheight, yellow)
            Enemies.append(new_enemy)
            Enemies.remove(enemy_item)
            score=score+2
            


def Pl_move():
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        playsnd_movement()
        new_player.left()
    if keys[pygame.K_RIGHT]:
        playsnd_movement()
        new_player.right()

    if new_player.rect.x < 0:
        new_player.rect.x = 0
        
    elif new_player.rect.x > 760: 
        new_player.rect.x = 760




def finish():

    playsnd_dead()
    font             = pygame.font.Font('freesansbold.ttf', 32)
    game_over        = font.render('GAME OVER', True, orange , dgreen)
    goverRect        = game_over.get_rect()
    goverRect.center = (400, 300)
    draw_highscore()
    screen.blit(game_over, goverRect)



def coldetect():
    if new_player.rect.collidelist(Enemies) != -1:
        finish()
        pygame.display.flip()
        pygame.time.delay(2000)
        return True 
        
    return False
        
    

def draw_score():
    text = font.render('Score: ' + str(score), True, green, RECT_COLOR)
    screen.blit(text, (20, 15))


def draw_wavetime():
    wavetimetext = font.render('Next Wave in 3 seconds', True, green , blue)
    wavetimerect = wavetimetext.get_rect()
    wavetimerect.center = (400, 300) 
    screen.blit(wavetimetext,wavetimerect)


def draw_highscore():
    highscoretext = font.render('High Score:' + str(score), True, black, yellow)
    highscorerect = highscoretext.get_rect()
    highscorerect.center = (400,100)
    screen.blit(highscoretext,highscorerect)
