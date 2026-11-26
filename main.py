import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

player_x = 300
running = True

while running:   # game loop, repeats every frame till you close the window

    # keybinds
    for event in pygame.event.get():
        if event.type == pygame.QUIT:   # made X close window 
            running = False
    keys = pygame.key.get_pressed()

    # movement section/ out of bound
    if keys[pygame.K_LEFT]:
        player_x = player_x - 5
    if keys[pygame.K_RIGHT]:
        player_x = player_x + 5
    if player_x < 20:        # left wall
        player_x = 20
    if player_x > 580:       # right wall
        player_x = 580

    # drawing stuff
    screen.fill((10, 12, 24))
    pygame.draw.rect(screen, (80, 220, 140), (player_x - 20, 540, 40, 20))

    # 60 fps
    pygame.display.flip()
    clock.tick(60)

pygame.quit()