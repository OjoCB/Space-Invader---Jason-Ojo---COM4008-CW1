# game rules


# aliens speed up the less there are
def get_fleet_speed(aliens_left):
    if aliens_left < 10:
        return 4      # nearly all dead, fastest
    elif aliens_left < 20:
        return 3
    elif aliens_left < 30:
        return 2
    else:
        return 1      # loads left, slowest


# walls - stops player going off screen
def keep_in_bounds(player_x):
    if player_x < 20:        # left wall
        return 20
    if player_x > 580:       # right wall
        return 580
    return player_x          # fine, leave it


# alien gets hit - health cant go below 0
def take_damage(health, hits):
    health = health - hits   # take the hits off
    if health < 0:           # gone below 0
        health = 0           # put it back to 0
    return health


# won, lost or still playing
def check_game_state(lives, aliens_left, aliens_reached_player):
    if lives <= 0 or aliens_reached_player:   # no lives or aliens got down
        return "lost"
    if aliens_left == 0:                      # killed them all
        return "won"
    return "playing"                          # keep going