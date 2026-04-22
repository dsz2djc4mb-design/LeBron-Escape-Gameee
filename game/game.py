# game.py
# Peter Hakim & Zack Foulon
# Escape the Arena: The LeBron James

import pygame
import sys
from level1 import run_level1
from level2 import run_level2
from level3 import run_level3


def main():
    # --- 1. INITIALIZE ---
    pygame.init()

    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("LeBron's Escape: The Arena")

    # Fonts for different screen states
    font_main = pygame.font.SysFont("impact", 80)  # Impact looks like a sports font
    font_sub = pygame.font.SysFont("arial", 30)

    # 0: Menu, 1-3: Levels, 4: Win Screen
    level = 0
    running = True

    while running:
        # --- STATE 0: THE MAIN MENU ---
        if level == 0:
            screen.fill((255, 255, 255))

            # Draw Menu Graphics
            title = font_main.render("LEBRON'S ESCAPE", True, (0, 0, 0))
            sub = font_sub.render("Press [ SPACE ] to Start Your Career", True, (50, 50, 50))

            screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 180))
            screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 320))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        level = 1

        # --- STATE 1: THE ROOKIE SEASON ---
        elif level == 1:
            result = run_level1(screen)
            if result == "win":
                level = 2
            elif result == "quit":
                running = False
            # Restart stays at level 1

        # --- STATE 2: THE DEFENSIVE PRESSURE ---
        elif level == 2:
            result = run_level2(screen)
            if result == "win":
                level = 3
            elif result == "quit":
                running = False
            elif result == "restart":
                level = 2

        # --- STATE 3: THE 24-SECOND BLACKOUT ---
        elif level == 3:
            result = run_level3(screen)
            if result == "win":
                level = 4
            elif result == "quit":
                running = False
            elif result == "restart":
                level = 3

        # --- STATE 4: THE CHAMPIONSHIP WINNER ---
        elif level == 4:
            # Gold and Green Victory Screen
            screen.fill((0, 120, 0))

            win_title = font_main.render("CHAMPION!", True, (255, 215, 0))
            score_msg = font_sub.render("The King has reclaimed his throne.", True, (255, 255, 255))
            restart_msg = font_sub.render("Press [ R ] to Restart Career", True, (200, 200, 200))

            screen.blit(win_title, (WIDTH // 2 - win_title.get_width() // 2, 150))
            screen.blit(score_msg, (WIDTH // 2 - score_msg.get_width() // 2, 280))
            screen.blit(restart_msg, (WIDTH // 2 - restart_msg.get_width() // 2, 400))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        level = 0

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()