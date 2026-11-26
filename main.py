import pygame
import random

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)   # text for score
big_font = pygame.font.Font(None, 60)   # big text for win/lose

# draws the alien pictures
def make_alien_picture(kind):
    picture = pygame.Surface((30, 20), pygame.SRCALPHA)   # see through background

    if kind == "boss":                   # red, pointy head
        colour = (230, 40, 40)
        pygame.draw.polygon(picture, colour, [(15, 0), (27, 10), (3, 10)])   # head
        pygame.draw.rect(picture, colour, (5, 10, 20, 5))                    # body
        pygame.draw.rect(picture, colour, (3, 15, 5, 5))                     # left leg
        pygame.draw.rect(picture, colour, (22, 15, 5, 5))                    # right leg

    elif kind == "captain":              # purple, horns
        colour = (170, 80, 255)
        pygame.draw.rect(picture, colour, (5, 5, 20, 12))     # body
        pygame.draw.rect(picture, colour, (5, 0, 4, 5))       # left horn
        pygame.draw.rect(picture, colour, (21, 0, 4, 5))      # right horn
        pygame.draw.rect(picture, colour, (2, 17, 6, 3))      # left foot
        pygame.draw.rect(picture, colour, (22, 17, 6, 3))     # right foot

    elif kind == "drone":                # blue, claws
        colour = (90, 200, 255)
        pygame.draw.rect(picture, colour, (4, 4, 22, 11))     # body
        pygame.draw.rect(picture, colour, (0, 8, 4, 8))       # left claw
        pygame.draw.rect(picture, colour, (26, 8, 4, 8))      # right claw
        pygame.draw.rect(picture, colour, (7, 15, 4, 5))      # left leg
        pygame.draw.rect(picture, colour, (19, 15, 4, 5))     # right leg

    else:                                # baby, yellow, round
        colour = (255, 210, 70)
        pygame.draw.ellipse(picture, colour, (1, 0, 28, 15))  # round head
        for leg_x in [2, 9, 16, 23]:                          # 4 little legs
            pygame.draw.rect(picture, colour, (leg_x, 14, 4, 6))

    pygame.draw.rect(picture, (10, 12, 24), (9, 6, 4, 3))     # left eye
    pygame.draw.rect(picture, (10, 12, 24), (17, 6, 4, 3))    # right eye
    return picture

# main class alien stuff
class Alien(pygame.sprite.Sprite):
    def __init__(self, x, y, kind, points, health):
        super().__init__()
        self.image = make_alien_picture(kind)          # alien picture
        self.rect = self.image.get_rect(topleft=(x, y))   # hitbox + spawn spot
        self.points = points                           # how much its worth
        self.health = health                           # how many hits to kill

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

# alien bullet stuff
class AlienBullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((4, 12))    # thin bullet
        self.image.fill((255, 80, 80))          # red so you can tell its theirs
        self.rect = self.image.get_rect(midtop=(x, y))   # spawns under the alien

    def update(self):
        self.rect.y = self.rect.y + 5           # goes down
        if self.rect.top > 600:                 # gone off bottom of screen
            self.kill()                         # delete it

# barrier block stuff
class BarrierBlock(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((6, 6))     # tiny square
        self.image.fill((60, 220, 90))          # green
        self.rect = self.image.get_rect(topleft=(x, y))   # hitbox + where it goes

# alien types - kind, points, health
boss = ("boss", 30, 3)          # strongest, nerfed from 4 hits to 3
captain = ("captain", 25, 3)    # tough
drone = ("drone", 20, 2)        # medium
baby = ("baby", 10, 1)          # weakest
rows = [boss, captain, drone, baby, baby]   # top row to bottom row

# alien spawner - 5 rows of 8
def make_aliens():
    aliens = pygame.sprite.Group()
    for row in range(5):
        kind, points, health = rows[row]            # get this rows alien type
        for column in range(8):
            x = 60 + column * 60          # spaces them out sideways
            y = 60 + row * 35             # spaces them out downwards
            aliens.add(Alien(x, y, kind, points, health))
    return aliens                         # hand back the full fleet

# barrier spawner - 4 barriers
def make_barriers():
    barriers = pygame.sprite.Group()
    for b in range(4):
        left = 42 + b * 150                 # spaces the barriers out
        for row in range(6):                # 6 blocks tall
            for column in range(11):        # 11 blocks wide
                barriers.add(BarrierBlock(left + column * 6, 460 + row * 6))   # add a block
    return barriers                         # hand back all the blocks

aliens = make_aliens()       # spawn aliens
barriers = make_barriers()   # spawn barriers

player_x = 300
lives = 3               # how many lives
safe_until = 0          # cant get hit till this time (after respawn)

fleet_direction = 1     # 1 right, -1 left
fleet_speed = 1         # alien speed

bullets = pygame.sprite.Group()   # all the bullets
next_shot = 0                     # when you can shoot again
score = 0                         # players score

alien_bullets = pygame.sprite.Group()   # all the alien bullets
next_alien_shot = 1000                  # when aliens can shoot next

game_state = "playing"    # playing, won or lost

running = True

while running:   # game loop, runs every frame till window closed

    # keybinds
    for event in pygame.event.get():
        if event.type == pygame.QUIT:   # made X close window
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_state != "playing":
            # restart - put everything back to the start
            aliens = make_aliens()          # new aliens
            barriers = make_barriers()      # new barriers
            bullets.empty()                 # clear my bullets
            alien_bullets.empty()           # clear alien bullets
            player_x = 300                  # back to middle
            lives = 3                       # full lives
            score = 0                       # score back to 0
            fleet_direction = 1             # aliens go right again
            safe_until = 0
            game_state = "playing"          # start playing again

    # win or lose screen
    if game_state != "playing":
        screen.fill((10, 12, 24))
        if game_state == "won":
            title = big_font.render("YOU WIN!", True, (80, 220, 140))     # green
        else:
            title = big_font.render("GAME OVER", True, (230, 40, 40))     # red
        screen.blit(title, title.get_rect(center=(300, 240)))             # middle of screen
        final = font.render("Score: " + str(score), True, (255, 255, 255))   # final score
        screen.blit(final, final.get_rect(center=(300, 300)))
        again = font.render("Press R to play again", True, (255, 255, 255))   # restart text
        screen.blit(again, again.get_rect(center=(300, 340)))
        pygame.display.flip()
        clock.tick(60)
        continue             # skip the rest of the loop, game is paused

    keys = pygame.key.get_pressed()

    # shooting
    if (keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0]) and pygame.time.get_ticks() >= next_shot:   # space or left click
        bullets.add(Bullet(player_x, 540))            # new bullet
        next_shot = pygame.time.get_ticks() + 250     # wait 0.25 sec before next one

    # movement section/ out of bound
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:     # left arrow or A
        player_x = player_x - 5
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:    # right arrow or D
        player_x = player_x + 5
    if player_x < 20:        # left wall
        player_x = 20
    if player_x > 580:       # right wall
        player_x = 580

    # aliens speed up the less there are
    if len(aliens) < 10:
        fleet_speed = 4      # nearly all dead, fastest
    elif len(aliens) < 20:
        fleet_speed = 3
    elif len(aliens) < 30:
        fleet_speed = 2
    else:
        fleet_speed = 1      # loads left, slowest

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

    # aliens shoot back
    if pygame.time.get_ticks() >= next_alien_shot and len(aliens) > 0:
        picked = random.choice(aliens.sprites())          # pick a random alien
        shooter = picked
        for alien in aliens:                              # find lowest one in that column
            if alien.rect.x == picked.rect.x and alien.rect.bottom > shooter.rect.bottom:
                shooter = alien
        alien_bullets.add(AlienBullet(shooter.rect.centerx, shooter.rect.bottom))   # fire
        next_alien_shot = pygame.time.get_ticks() + random.randint(400, 1100)   # random wait

    bullets.update()         # move bullets
    alien_bullets.update()   # move alien bullets

    # barriers getting broken
    pygame.sprite.groupcollide(barriers, bullets, True, True)         # my bullets break blocks
    pygame.sprite.groupcollide(barriers, alien_bullets, True, True)   # alien bullets break blocks
    pygame.sprite.groupcollide(barriers, aliens, True, False)         # aliens crush blocks

    # alien bullet hits player
    player_rect = pygame.Rect(player_x - 20, 540, 40, 20)   # players hitbox
    if pygame.time.get_ticks() >= safe_until:                # not safe anymore
        for alien_bullet in alien_bullets:
            if alien_bullet.rect.colliderect(player_rect):   # got hit
                lives = lives - 1                            # lose a life
                alien_bullets.empty()                        # clear all alien bullets
                player_x = 300                               # respawn in middle
                safe_until = pygame.time.get_ticks() + 1500  # 1.5 sec safe time
                break                                        # only lose 1 life

    # out of lives
    if lives <= 0:
        game_state = "lost"      # no lives left

    # aliens reach the player
    for alien in aliens:
        if alien.rect.bottom >= 540:   # got down to the player
            game_state = "lost"

    # bullet hits alien - bullet deleted, alien loses health
    hits = pygame.sprite.groupcollide(aliens, bullets, False, True)
    for alien, bullets_that_hit in hits.items():
        alien.health = alien.health - len(bullets_that_hit)   # take damage
        if alien.health <= 0:                                  # dead
            score = score + alien.points                       # get its points
            alien.kill()                                       # delete it

    # all aliens dead
    if len(aliens) == 0:
        game_state = "won"       # killed them all

    # drawing stuff
    screen.fill((10, 12, 24))
    barriers.draw(screen)    # draw barriers
    aliens.draw(screen)      # draw aliens
    bullets.draw(screen)     # draw bullets
    alien_bullets.draw(screen)   # draw alien bullets
    blinking = pygame.time.get_ticks() < safe_until and (pygame.time.get_ticks() // 100) % 2 == 0
    if not blinking:         # flashes while safe
        pygame.draw.rect(screen, (80, 220, 140), (player_x - 20, 540, 40, 20))
    score_text = font.render("Score: " + str(score), True, (255, 255, 255))   # make the text
    screen.blit(score_text, (10, 10))                                         # put it top left
    lives_text = font.render("Lives: " + str(lives), True, (255, 255, 255))   # lives text
    screen.blit(lives_text, (500, 10))                                        # put it top right

    # 60 fps
    pygame.display.flip()
    clock.tick(60)

pygame.quit()