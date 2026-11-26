import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

# main class alien stuff
class Alien(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        super().__init__()
        self.image = pygame.Surface((30, 20))   # alien body
        self.image.fill(colour)                 # colour it in
        self.rect = self.image.get_rect(topleft=(x, y))   # hitbox + spawn spot

# alien spawner
aliens = pygame.sprite.Group()
for column in range(8):
    x = 60 + column * 60          # spaces them out
    aliens.add(Alien(x, 80, (200, 80, 255)))

player_x = 300

fleet_direction = 1     # 1 right, -1 left
fleet_speed = 1         # alien speed

running = True

while running:   # game loop, runs every frame till window closed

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

    # alien movement
    for alien in aliens:     # moves all aliens
        alien.rect.x = alien.rect.x + fleet_speed * fleet_direction

    # alien hits edge
    for alien in aliens:
        if alien.rect.right > 600 or alien.rect.left < 0:   # touching a side
            fleet_direction = fleet_direction * -1          # flip direction
            for a in aliens:
                a.rect.y = a.rect.y + 20                    # all drop down
            break                                           # stops double flip

    # drawing stuff
    screen.fill((10, 12, 24))
    aliens.draw(screen)      # draw aliens
    pygame.draw.rect(screen, (80, 220, 140), (player_x - 20, 540, 40, 20))

    # 60 fps
    pygame.display.flip()
    clock.tick(60)

pygame.quit()