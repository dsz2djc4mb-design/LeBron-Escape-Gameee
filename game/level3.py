# level3.py
# Peter Hakim & Zack Foulon
# Escape the Arena - Level 3: Blackout
import pygame


def run_level3(screen):
    font = pygame.font.SysFont(None, 36)
    large_font = pygame.font.SysFont(None, 70)
    clock = pygame.time.Clock()

    # --- 1. ASSETS ---
    try:
        player_img = pygame.image.load("assets/lebron.png").convert_alpha()
        player_img = pygame.transform.scale(player_img, (40, 80))
        guard_img = pygame.image.load("assets/ref.png").convert_alpha()
        guard_img = pygame.transform.scale(guard_img, (50, 80))
        trophy_img = pygame.image.load("assets/nbachip.png").convert_alpha()
        trophy_img = pygame.transform.scale(trophy_img, (40, 60))
        portal_img = pygame.image.load("assets/portal.png").convert_alpha()
        portal_img = pygame.transform.scale(portal_img, (60, 90))
    except:
        player_img = guard_img = trophy_img = portal_img = None

    # --- 2. DARKNESS SETUP ---
    fog = pygame.Surface((800, 600))

    # --- 3. HARDER STATE ---
    player = pygame.Rect(50, 50, 40, 80)
    key = pygame.Rect(50, 500, 40, 60)
    door = pygame.Rect(720, 500, 60, 90)

    # Faster Guards
    guard1 = pygame.Rect(300, 100, 50, 80)
    guard2 = pygame.Rect(600, 400, 50, 80)
    g1_speed = 10  # Speed increased
    g2_speed = -12  # Speed increased

    # SHOT CLOCK (24 Seconds)
    # 24 seconds * 60 frames per second = 1440 frames
    timer_frames = 24 * 60

    walls = [
        pygame.Rect(200, 0, 30, 480),  # Tighter gap
        pygame.Rect(500, 120, 30, 480)  # Tighter gap
    ]

    has_key = False
    game_started = False
    level_failed = False
    fail_reason = ""

    while True:
        screen.fill((15, 15, 25))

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

            # Update Timer
            timer_frames -= 1
            if timer_frames <= 0:
                level_failed = True
                fail_reason = "SHOT CLOCK VIOLATION!"

            # Move Guards
            guard1.y += g1_speed
            if guard1.bottom > 600 or guard1.top < 0: g1_speed *= -1
            guard2.y += g2_speed
            if guard2.bottom > 600 or guard2.top < 0: g2_speed *= -1

            # Collisions
            if player.colliderect(guard1) or player.colliderect(guard2):
                level_failed = True
                fail_reason = "TECHNICAL FOUL!"
            for wall in walls:
                if player.colliderect(wall):
                    level_failed = True
                    fail_reason = "OUT OF BOUNDS!"
            if player.colliderect(key): has_key = True
            if player.colliderect(door) and has_key: return "win"

        # --- DRAWING ---
        for wall in walls: pygame.draw.rect(screen, (100, 0, 0), wall)
        if portal_img: screen.blit(portal_img, door)
        if not has_key and trophy_img: screen.blit(trophy_img, key)
        if guard_img:
            screen.blit(guard_img, guard1)
            screen.blit(guard_img, guard2)
        if player_img: screen.blit(player_img, player)

        # --- FOG (Smaller Light for Harder Difficulty) ---
        fog.fill((0, 0, 0))
        # Radius reduced to 100 for "Hall of Fame" difficulty
        pygame.draw.circle(fog, (255, 255, 255), player.center, 100)
        fog.set_colorkey((255, 255, 255))
        screen.blit(fog, (0, 0))

        # --- UI ---
        # Draw the Timer (Shot Clock)
        seconds_left = max(0, timer_frames // 60)
        timer_color = (255, 0, 0) if seconds_left < 5 else (255, 255, 255)
        timer_txt = large_font.render(str(seconds_left), True, timer_color)
        screen.blit(timer_txt, (730, 20))

        if not game_started:
            msg = font.render("FINAL ROUND: 24 SECONDS TO GLORY", True, (255, 255, 255))
            screen.blit(msg, (180, 80))
        elif level_failed:
            msg = font.render(fail_reason + " Press R", True, (255, 0, 0))
            screen.blit(msg, (200, 280))

        pygame.display.flip()
        clock.tick(60)