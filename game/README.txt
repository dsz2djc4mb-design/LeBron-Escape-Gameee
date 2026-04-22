LEBRON’S ESCAPE: THE HALL OF FAME EDITION
Authors: Peter Hakim & Zack Foulon
Course: CS 1400 - Assignment Ten (Adventure Game)

ABSTRACT
LeBron’s Escape is a high stakes, narrative driven 2D adventure.
Players control LeBron James as he navigates three intense "Arena" levels to reclaim basically his championship trophies.
The game transitions from a standard maze into a high speed defensive gauntlet, ending in a "Blackout" round.

We utilized advanced Pygame techniques to create a "Fog of War" flashlight effect and a 24-second Shot Clock,
forcing the player to balance speed with precision.
The game features custom sports-themed assets, automated "Ref" guards with specialized movement patterns,
and a modular state-machine architecture.

WORK SECTION
Total Hours Worked: Like 20-27 Hours

Main Victories and Challenges:
Asset Integration: A major victory was successfully moving from simple color rectangles to custom transparent PNGs for LeBron, the Refs, and the Trophies. This required learning how to use pygame.transform.scale and convert_alpha() to keep the game looking professional.
State Management: Implementing the "Fog of War" flashlight effect in Level 3 was our biggest technical challenge. It required creating a separate Surface and using colorkeys to manipulate transparency in real-time.
Collision Accuracy: Adjusting the hitboxes for LeBron was difficult because his character sprite is taller than a standard square (40x80). We had to carefully design the maze gaps to ensure the gameplay felt fair.

Partner Collaboration (Peter Hakim & Zach Toulon):
Pros: Working as a team allowed us to peer review our logic in real time. We could split the workload: one person focused on the visual "Feel" and asset scaling, while the other focused on basically the "State" logic and collision math.
Cons: Coordination took extra time. Sometimes we had to spend an hour just making sure our different level files were communicating correctly with the main game.py file.
Future Improvements: In the future, we could improve by using a shared version control system like GitHub to sync our code more frequently and avoid manual file transfers.

TECHNICAL DETAILS
Library Functionality: Used pygame.Surface and set_colorkey for dynamic lighting.
Complexity: Level 3 manages player movement, two independent guard patrol paths, and a frame-counting countdown timer.
Cheat Code: Press the [+] key on the keyboard to skip any level.

CONTROLS
Mouse: Move LeBron (Hover over him at the start to "Tip Off").
[R] Key: Restart the current level after a Foul or Shot Clock violation.
[Space]: Start the game from the Main Menu.
