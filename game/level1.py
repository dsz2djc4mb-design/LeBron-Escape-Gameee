# level1.py
# Peter Hakim & Zack Foulon
# CS 1400 - Adventure Game: LeBron's Escape

import pygame


def run_level1(screen):
    """
    Level 1: The Championship Pursuit.
    LeBron must grab the trophy and reach the portal to advance.
    """
    # --- 1. SETUP ---
    font = pygame.font.SysFont(None, 36)
    clock = pygame.time.Clock()

    # --- 2. LOAD ASSETS ---
    try:
        # Load LeBron
        player_img = pygame.image.load("assets/lebron.png").convert_alpha()
        player_img = pygame.transform.scale(player_img, (40, 80))

        # Load Portal
        portal_img = pygame.image.load("assets/portal.png").convert_alpha()
        portal_img = pygame.transform.scale(portal_img, (60, 90))

        # Load Trophy (The Key)
        trophy_img = pygame.image.load("assets/nbachip.png").convert_alpha()
        # Scaled to be roughly square for the key slot
        trophy_img = pygame.transform.scale(trophy_img, (40, 60))

    except Exception as e:
        print(f"Asset Error: {e}. Check your assets folder names!")
        player_img = None
        portal_img = None
        trophy_img = None

    # --- 3. GAME OBJECTS (State) ---
    player = pygame.Rect(50, 50, 40, 80)
    key = pygame.Rect(350, 250, 40, 60)  # Matches trophy scale
    door = pygame.Rect(700, 450, 60, 90)

    # Maze layout
    walls = [
        pygame.Rect(220, 0, 30, 350),
        pygame.Rect(480, 200, 30, 400),
    ]

    has_key = False
    game_started = False
    level_failed = False

    # --- 4. LEVEL LOOP ---
    while True:
        screen.fill((230, 230, 230))  # Light court gray

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            # Start when mouse touches LeBron
            if event.type == pygame.MOUSEMOTION and not game_started:
                if player.collidepoint(event.pos):
                    game_started = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_PLUS or event.key == pygame.K_KP_PLUS:
                    return "win"
                if event.key == pygame.K_r:
                    return "restart"

        # --- LOGIC ---
        if game_started and not level_failed:
            player.center = pygame.mouse.get_pos()

            # Wall Collisions
            for wall in walls:
                if player.colliderect(wall):
                    level_failed = True

            # Trophy Pickup
            if player.colliderect(key):
                has_key = True

            # Goal Reach
            if player.colliderect(door) and has_key:
                return "win"

        # --- DRAWING ---
        # Draw Walls
        for wall in walls:
            pygame.draw.rect(screen, (40, 40, 40), wall)

        # Draw Goal (Portal)
        if portal_img:
            portal_img.set_alpha(255 if has_key else 100)
            screen.blit(portal_img, door)
        else:
            pygame.draw.rect(screen, (0, 255, 0), door)

        # Draw Trophy (Key)
        if not has_key:
            if trophy_img:
                screen.blit(trophy_img, key)
            else:
                pygame.draw.rect(screen, (255, 215, 0), key)

        # Draw LeBron (Player)
        if player_img:
            screen.blit(player_img, player)
        else:
            pygame.draw.rect(screen, (0, 0, 255), player)

        # HUD Text
        if not game_started:
            msg = font.render("Hover over LeBron to reclaim the ring!", True, (0, 0, 255))
            screen.blit(msg, (200, 100))
        elif level_failed:
            msg = font.render("TURNOVER! Press 'R' to Restart", True, (200, 0, 0))
            screen.blit(msg, (230, 280))
        elif has_key:
            msg = font.render("Championship Secured! Get to the Portal!", True, (0, 150, 0))
            screen.blit(msg, (180, 20))

        pygame.display.flip()
        clock.tick(60)