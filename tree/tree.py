"""Animated ASCII Christmas tree. Open this file with Python Launcher to run it."""

import os
import random
import shutil
import sys
import time


RESET = "\033[0m"
GREEN = ("\033[38;5;22m", "\033[38;5;28m", "\033[38;5;34m", "\033[38;5;40m")
GOLD = "\033[38;5;220m"
RED = "\033[38;5;196m"
BLUE = "\033[38;5;39m"
WHITE = "\033[38;5;255m"
DIM = "\033[38;5;240m"
CODE = (
    "import random, time",
    "snow = ['*', '.', '❄']",
    "for branch in range(height):",
    "    lights = random.choice(colors)",
    "    print(tree[branch])",
    "time.sleep(0.12)  # ✨",
)


def paint(code, text, enabled):
    return f"{code}{text}{RESET}" if enabled else text


def frame(width, height, tick, snow, colored):
    screen = [[" "] * width for _ in range(height)]
    inks = [[""] * width for _ in range(height)]

    def put(y, x, char, ink=""):
        if 0 <= y < height and 0 <= x < width:
            screen[y][x] = char
            inks[y][x] = ink

    center = width // 2
    code_height = min(7, max(4, height // 5))
    tree_height = max(5, min(height - code_height - 5, width // 2, 24))
    top = max(1, (height - code_height - tree_height - 2) // 2)
    half_max = min((width - 4) // 2, tree_height + 2)

    # Sparse stars behind a dense, text-shaped evergreen.
    for _ in range(max(18, width * height // 42)):
        y, x = random.randrange(height), random.randrange(width)
        put(y, x, random.choice(("·", ".", "✧")), DIM)
    put(top, center, "★" if tick % 6 < 3 else "✦", GOLD)
    glyphs = "0123456789abcdefxyz<>[]{};:"
    for row in range(tree_height):
        y = top + row + 1
        half = min(half_max, int((row + 1) * half_max / tree_height) + 1)
        for x in range(center - half, center + half + 1):
            char = random.choice(glyphs)
            ink = GREEN[(row // 2 + (x // 5) + tick // 4) % len(GREEN)]
            if (x * 11 + row * 7 + tick) % 47 == 0:
                char, ink = "●", random.choice((RED, BLUE, GOLD))
            elif (x * 5 + row * 3 + tick) % 19 == 0:
                char, ink = random.choice(("●", "◆")), random.choice((RED, BLUE, GOLD))
            put(y, x, char, ink)

    trunk_y = top + tree_height + 1
    for y in range(trunk_y, trunk_y + 2):
        put(y, center, "▌", "\033[38;5;130m")
        put(y, center + 1, "▐", "\033[38;5;94m")

    for y, x, flake in snow:
        put(y, x, flake, WHITE)

    # The scrolling code at the foot of the shot mirrors the original short.
    panel_y = max(0, height - code_height)
    filename = "  christmas_tree.py"
    for index, char in enumerate(filename[:width]):
        put(panel_y, index, char, DIM)
    for line_no in range(1, code_height):
        source = CODE[(tick // 5 + line_no - 1) % len(CODE)]
        text = f"{line_no:>3}  {source}"[:width]
        for index, char in enumerate(text):
            ink = GOLD if "random" in source or "time" in source else GREEN[1]
            put(panel_y + line_no, index, char, ink)

    lines = []
    for y, row in enumerate(screen):
        lines.append("".join(paint(inks[y][x], char, colored) if inks[y][x] else char
                             for x, char in enumerate(row)).rstrip())
    return "\n".join(lines)


def main():
    if not sys.stdout.isatty():
        print("Open tree.py with Python Launcher (or run it in Terminal) to see the animation.")
        return

    colored = os.environ.get("NO_COLOR") is None
    width, height = shutil.get_terminal_size((80, 30))
    width, height = max(32, width), max(16, height)
    flakes = [(random.randrange(height), random.randrange(width), random.choice(("·", "*", "❄")))
              for _ in range(max(20, width // 2))]
    if colored:
        sys.stdout.write("\033[?25l")
    try:
        tick = 0
        while True:
            width, height = shutil.get_terminal_size((80, 30))
            width, height = max(32, width), max(16, height)
            flakes = [((y + 1) % height, (x + random.choice((-1, 0, 0, 1))) % width, char)
                      for y, x, char in flakes]
            if random.random() < 0.45:
                flakes.append((0, random.randrange(width), random.choice(("·", "*", "❄"))))
            flakes = flakes[-max(20, width // 2):]
            sys.stdout.write("\033[2J\033[H" + frame(width, height, tick, flakes, colored) + "\n")
            sys.stdout.flush()
            tick += 1
            time.sleep(0.12)
    except KeyboardInterrupt:
        pass
    finally:
        if colored:
            sys.stdout.write(RESET + "\033[?25h\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
