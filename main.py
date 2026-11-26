import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)   # text for score

# main class alien stuff
class Alien(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        super().__init__()
        self.image = pygame.Surface((30, 20))   # alien body
        self.image.fill(colour)                 # colour it in
        self.rect = self.image.get_rect(topleft=(x, y))   # hitbox + spawn spot

# bullet stuff
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((4, 12))    # thin bullet
        self.image.fill((255, 255, 255))        # white
        self.rect = self.image.get_rect(midbottom=(x, y))   # spawns on top of player

    def update(self):
        self.rect.y = self.rect.y - 8           # goes up
        if self.rect.bottom < 0:                # gone off top of screen
            self.kill()                         # delete it

# alien spawner
aliens = pygame.sprite.Group()
for column in range(8):
    x = 60 + column * 60          # spaces them out
    aliens.add(Alien(x, 80, (200, 80, 255)))

player_x = 300

fleet_direction = 1     # 1 right, -1 left
fleet_speed = 1         # alien speed

bullets = pygame.sprite.Group()   # all the bullets
next_shot = 0                     # when you can shoot again
score = 0                         # players score

running = True

while running:   # game loop, runs every frame till window closed

    # keybinds
    for event in pygame.event.get():
        if event.type == pygame.QUIT:   # made X close window
            running = False
    keys = pygame.key.get_pressed()

    # shooting
    if keys[pygame.K_SPACE] and pygame.time.get_ticks() >= next_shot:
        bullets.add(Bullet(player_x, 540))            # new bullet
        next_shot = pygame.time.get_ticks() + 250     # wait 0.25 sec before next one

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

    bullets.update()         # move bullets

    # bullet hits alien
    hits = pygame.sprite.groupcollide(aliens, bullets, True, True)   # deletes both
    score = score + len(hits) * 10                                   # 10 points each

    # drawing stuff
    screen.fill((10, 12, 24))
    aliens.draw(screen)      # draw aliens
    bullets.draw(screen)     # draw bullets
    pygame.draw.rect(screen, (80, 220, 140), (player_x - 20, 540, 40, 20))
    score_text = font.render("Score: " + str(score), True, (255, 255, 255))   # make the text
    screen.blit(score_text, (10, 10))                                         # put it top left

    # 60 fps
    pygame.display.flip()
    clock.tick(60)

pygame.quit()