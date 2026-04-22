# level1.py
# Peter Hakim
# CS 1400 Adventure Game - Level 1

import sys, pygame, os
from pygame import Vector2

pygame.init()

WIDTH = 1200
HEIGHT = 900

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Level 1 - Escape the Arena")

MOUSE_ON_PLAYER_DISTANCE = 10
DIE_BY_MAP = False

def pixel_collision(item1, item2):
    pos1 = item1["pos"]
    pos2 = item2["pos"]
    mask1 = item1["mask"]
    mask2 = item2["mask"]

    pos1_temp = pos1 - Vector2(mask1.get_size())/2
    pos2_temp = pos2 - Vector2(mask2.get_size())/2
    offset = pos2_temp - pos1_temp

    return mask1.overlap(mask2, offset) is not None


def draw_image_centered(screen, image, pos):
    rect = image.get_rect()
    screen.blit(image, (pos.x - rect.width//2, pos.y - rect.height//2))


def add_game_object(game_objects, name, width, height, x, y, visible=True):
    info = {}
    game_objects[name] = info

    image = pygame.image.load(os.path.join("Assets", name + ".png")).convert_alpha()

    info["name"] = name
    info["pos"] = Vector2(x, y)
    info["image"] = pygame.transform.smoothscale(image, (width, height))
    info["mask"] = pygame.mask.from_surface(info["image"])
    info["visible"] = visible


def main():

    game_objects = {}

    screen = pygame.display.set_mode((WIDTH, HEIGHT))

    # GAME OBJECTS
    add_game_object(game_objects, "map", WIDTH, HEIGHT, WIDTH/2, HEIGHT/2)
    add_game_object(game_objects, "alien1", 60, 60, 150, 250)
    add_game_object(game_objects, "key", 50, 50, 500, 700)
    add_game_object(game_objects, "door", 200, 200, 1000, 300)
    add_game_object(game_objects, "trap", 100, 100, 600, 500)
    add_game_object(game_objects, "died", 100, 100, 600, 500, False)

    # STATE
    game_objects["alien1"]["is_alive"] = True
    game_objects["key"]["key_found"] = False

    font = pygame.font.SysFont('monospace', 28)

    is_started = False
    message = "Move mouse over player to start"

    clock = pygame.time.Clock()

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # CHEAT CODE
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_PLUS:
                    message = "Cheat used - Level Complete!"
                    return

        keys = pygame.key.get_pressed()

        player = game_objects["alien1"]

        if player["is_alive"]:

            key = game_objects["key"]
            trap = game_objects["trap"]
            door = game_objects["door"]

            if is_started:

                player["old_pos"] = player["pos"]
                player["pos"] = Vector2(pygame.mouse.get_pos())

                # KEY
                if not key["key_found"] and pixel_collision(player, key):
                    key["key_found"] = True
                    key["visible"] = False
                    door["visible"] = True

                # TRAP (LOSE)
                if pixel_collision(player, trap):
                    message = "You Lost! Press R to restart (close game)"
                    player["is_alive"] = False
                    player["visible"] = False

                # MAP COLLISION
                if pixel_collision(player, game_objects["map"]):
                    player["pos"] = player["old_pos"]

                # WIN CONDITION
                if pixel_collision(player, door) and key["key_found"]:
                    message = "You Win! Level Complete!"
                    pygame.mouse.set_visible(True)

            else:
                mouse = Vector2(pygame.mouse.get_pos())
                if mouse.distance_to(player["pos"]) < MOUSE_ON_PLAYER_DISTANCE:
                    is_started = True
                    pygame.mouse.set_visible(False)
                    message = "Find the key and escape!"

        # DRAW
        screen.fill((120, 120, 120))

        for obj in game_objects.values():
            if obj.get("visible", True):
                draw_image_centered(screen, obj["image"], obj["pos"])

        text = font.render(message, True, (255, 255, 0))
        screen.blit(text, (20, 20))

        pygame.display.flip()
        clock.tick(60)


main()