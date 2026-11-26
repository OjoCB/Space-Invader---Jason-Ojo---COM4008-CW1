# normal = normal case, boundary = right on the edge, failure = weird case

from rules import get_fleet_speed, keep_in_bounds, take_damage, check_game_state


# fleet speed tests

def test_speed_full_fleet():                 # normal - all 40 alive
    assert get_fleet_speed(40) == 1

def test_speed_half_dead():                  # normal - 15 left
    assert get_fleet_speed(15) == 3

def test_speed_exactly_30():                 # boundary - 30 isnt less than 30
    assert get_fleet_speed(30) == 1

def test_speed_exactly_10():                 # boundary - 10 isnt less than 10
    assert get_fleet_speed(10) == 3

def test_speed_last_alien():                 # boundary - 1 left
    assert get_fleet_speed(1) == 4

def test_speed_no_aliens():                  # failure - no aliens, shouldnt crash
    assert get_fleet_speed(0) == 4


# wall tests

def test_player_in_middle():                 # normal - not near a wall
    assert keep_in_bounds(300) == 300

def test_player_past_left_wall():            # boundary - just past left
    assert keep_in_bounds(15) == 20

def test_player_past_right_wall():           # boundary - just past right
    assert keep_in_bounds(590) == 580

def test_player_exactly_on_wall():           # boundary - right on the wall
    assert keep_in_bounds(20) == 20

def test_player_way_off_screen():            # failure - miles off
    assert keep_in_bounds(-500) == 20


# damage tests

def test_drone_hit_once():                   # normal - drone has 2 health
    assert take_damage(2, 1) == 1

def test_baby_killed():                      # boundary - goes to exactly 0
    assert take_damage(1, 1) == 0

def test_health_never_negative():            # failure - more hits than health
    assert take_damage(1, 3) == 0


# win / lose tests

def test_still_playing():                    # normal - still going
    assert check_game_state(3, 20, False) == "playing"

def test_out_of_lives():                     # boundary - last life gone
    assert check_game_state(0, 20, False) == "lost"

def test_all_aliens_dead():                  # boundary - last alien killed
    assert check_game_state(2, 0, False) == "won"

def test_aliens_reached_player():            # normal - aliens got down
    assert check_game_state(3, 20, True) == "lost"

def test_negative_lives():                   # failure - lives below 0 somehow
    assert check_game_state(-1, 20, False) == "lost"