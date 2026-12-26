"""
Terminal Dino Jump Game
Press SPACE to jump over the cactus. Press Q to quit.
Run with: python dino_game.py
Windows only - uses msvcrt for keyboard input.
"""

import msvcrt
import time
import os

WIDTH = 50
JUMP_DURATION = 10


def clear_screen():
    os.system("cls")


def draw_frame(dino_row, cactus_pos, score):
    clear_screen()
    print(f"  SCORE: {score}")
    print("  " + "-" * WIDTH)

    for row in range(2, -1, -1):
        line = [" "] * WIDTH

        if row == dino_row:
            line[2] = "T"
            line[3] = "r"

        if row == 0 and cactus_pos is not None and 0 <= cactus_pos < WIDTH:
            line[cactus_pos] = "^"

        print("  " + "".join(line))

    print("  " + "-" * WIDTH)
    print("\n  [SPACE] = Jump    [Q] = Quit")


def main():
    score = 0
    cactus_pos = WIDTH - 1
    jump_frame = 0
    speed = 0.07

    print("Get ready! Press any key to start...")
    msvcrt.getch()

    while True:
        if msvcrt.kbhit():
            key = msvcrt.getch()

            if key in (b" ", b"w"):
                if jump_frame == 0:
                    jump_frame = 1
            elif key in (b"q", b"Q"):
                print("\nThanks for playing!")
                return

        if jump_frame == 0:
            dino_row = 0
        else:
            half = JUMP_DURATION // 2
            if jump_frame <= half:
                dino_row = min(2, (jump_frame * 2) // half + 1) if half else 2
            else:
                dino_row = min(2, ((JUMP_DURATION - jump_frame) * 2) // half + 1) if half else 0

            jump_frame += 1
            if jump_frame > JUMP_DURATION:
                jump_frame = 0
                dino_row = 0

        cactus_pos -= 1
        if cactus_pos < 0:
            cactus_pos = WIDTH - 1
            score += 1
            speed = max(0.03, speed - 0.002)

        if cactus_pos in (2, 3) and dino_row == 0:
            draw_frame(dino_row, cactus_pos, score)
            print("\n  *** CRASH! Game Over! ***")
            print(f"  Final Score: {score}")
            print("\n  Press any key to exit...")
            msvcrt.getch()
            return

        draw_frame(dino_row, cactus_pos, score)
        time.sleep(speed)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted. Bye!")
