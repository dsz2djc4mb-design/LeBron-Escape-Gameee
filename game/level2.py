# level2.py
# Peter Hakim & Zack Foulon
# Escape the Arena - Level 2: The Ref is Watching

import pygame


def run_level2(screen):
    font = pygame.font.SysFont(None, 36)
    clock = pygame.time.Clock()

    # --- 1. LOAD ASSETS ---
    try:
        player_img = pygame.image.load("assets/lebron.png").convert_alpha()
        player_img = pygame.transform.scale(player_img, (40, 80))

        # New Ref/Guard Image
        guard_img = pygame.image.load("assets/ref.png").convert_alpha()
        guard_img = pygame.transform.scale(guard_img, (50, 80))  # Refs are tall too!

        ball_img = pygame.image.load("assets/basketball.png").convert_alpha()
        ball_img = pygame.transform.scale(ball_img, (30, 30))

        portal_img = pygame.image.load("assets/portal.png").convert_alpha()
        portal_img = pygame.transform.scale(portal_img, (60, 90))
    except Exception as e:
        print(f"Level 2 Asset Error: {e}")
        player_img = guard_img = ball_img = portal_img = None

    # --- 2. STATE ---
    player = pygame.Rect(50, 50, 40, 80)
    key = pygame.Rect(700, 50, 30, 30)  # Ball is in the top right
    door = pygame.Rect(700, 500, 60, 90)

    # Moving Guard State (The Ref)
    guard = pygame.Rect(380, 100, 50, 80)
    guard_speed = 8  # Faster than Level 1!

    # New Wall Layout
    walls = [
        pygame.Rect(0, 180, 650, 20),  # Top barrier
        pygame.Rect(150, 380, 650, 20)  # Bottom barrier
    ]

    has_key = False
    game_started = False
    level_failed = False

    while True:
        screen.fill((210, 210, 210))  # Different court shade

        for event in pygame.event.get():
            if event.type == pygame.QUIT: return "quit"
            if event.type == pygame.MOUSEMOTION and not game_started:
                if player.collidepoint(event.pos): game_started = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_PLUS: return "win"
                if event.key == pygame.K_r: return "restart"

        # --- LOGIC ---
        if game_started and not level_failed:
            player.center = pygame.mouse.get_pos()

            # ANIMATION: Guard moves up and down
            guard.y += guard_speed
            if guard.bottom > 600 or guard.top < 0:
                guard_speed *= -1  # Bounce

            # Collisions
            if player.colliderect(guard): level_failed = True
            for wall in walls:
                if player.colliderect(wall): level_failed = True
            if player.colliderect(key): has_key = True
            if player.colliderect(door) and has_key: return "win"

        # --- DRAWING ---
        for wall in walls:
            pygame.draw.rect(screen, (30, 30, 30), wall)

        # Portal
        if portal_img:
            portal_img.set_alpha(255 if has_key else 80)
            screen.blit(portal_img, door)

        # Basketball (Key)
        if not has_key:
            if ball_img:
                screen.blit(ball_img, key)
            else:
                pygame.draw.rect(screen, (255, 100, 0), key)

        # Ref (Guard)
        if guard_img:
            screen.blit(guard_img, guard)
        else:
            pygame.draw.rect(screen, (255, 0, 0), guard)

        # LeBron (Player)
        if player_img:
            screen.blit(player_img, player)
        else:
            pygame.draw.rect(screen, (0, 0, 255), player)

        # UI
        if not game_started:
            msg = font.render("LEVEL 2: Watch out for the Ref!", True, (0, 0, 0))
            screen.blit(msg, (220, 100))
        elif level_failed:
            msg = font.render("TECHNICAL FOUL! Press R to Restart", True, (200, 0, 0))
            screen.blit(msg, (180, 280))

        pygame.display.flip()
        clock.tick(60)