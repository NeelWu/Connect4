import pygame
import random
import math

PLAYER_WIDTH = 25/2
PLAYER_HEIGHT = 100/2

BALL_WIDTH = 20/2

TEXTSIZE =36
# pygame setup
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode(((1280/2), (720/2)))
clock = pygame.time.Clock()
running = True
dt = 0  

player_pos = pygame.Vector2(screen.get_width() * 0.9, screen.get_height() // 2)
player2_pos = pygame.Vector2(screen.get_width() * 0.1 - PLAYER_WIDTH, screen.get_height() // 2)
ball_pos = pygame.Vector2(screen.get_width()//2, screen.get_height()//2)
ball_direction = random.uniform(0, 2*math.pi)


font = pygame.font.SysFont('Arial', TEXTSIZE)
title_text = font.render("Krish Wu's Pong", True, [255, 255, 255])
title_text_rect = title_text.get_rect()
title_text_rect.center = (screen.get_width() // 2, 50)

frames_cooldown = 0

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    screen.blit(title_text, title_text_rect)

    player1 = pygame.draw.rect(screen, "red", (*player_pos, PLAYER_WIDTH, PLAYER_HEIGHT))
    player2 = pygame.draw.rect(screen, "blue", (*player2_pos, PLAYER_WIDTH, PLAYER_HEIGHT))
    ball = pygame.draw.circle(screen, "white", ball_pos, BALL_WIDTH)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt

    if keys[pygame.K_UP]:
        player2_pos.y -= 300 * dt
    if keys[pygame.K_DOWN]:
        player2_pos.y += 300 * dt
    
    if player_pos.y > screen.get_height() -PLAYER_HEIGHT:
        player_pos.y = screen.get_height() - PLAYER_HEIGHT
    elif player_pos.y < 0:
        player_pos.y = 0

    ball_pos.x += 200* math.cos(ball_direction) * dt
    ball_pos.y += 200* math.sin(ball_direction) * dt

    
    if player2_pos.y > screen.get_height() - PLAYER_HEIGHT:
        player2_pos.y = screen.get_height() - PLAYER_HEIGHT
    elif player2_pos.y < 0:
        player2_pos.y = 0
#keep ball on screen
    if ball_pos.y + BALL_WIDTH > screen.get_height() or ball_pos.y - BALL_WIDTH < 0:
        ball_direction = - ball_direction
    
    #if ball_pos.x == player_pos.x and ball_pos.y ==player_pos.y:
     #   ball_direction = -ball_direction

    #ball_s = pygame.Vector2(player2_pos.y()/2, player_pos.y()/2) #HW
#if pyball_pos.colliderect(player_pos):

    if pygame.Rect.colliderect(player1, ball) or pygame.Rect.colliderect(player2, ball):
        if frames_cooldown == 0:
            ball_direction = math.pi - ball_direction
            frames_cooldown = 3
    elif frames_cooldown > 0:
        frames_cooldown -= 1
        

    #HERE FOR HW

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()