"""Animated ASCII Christmas tree for Python Launcher (no Terminal window needed)."""

import random
import tkinter as tk


BACKGROUND = "#03070b"
GREENS = ("#07511f", "#08712b", "#10923b", "#20a84b")
LIGHTS = ("#ff4040", "#44aaff", "#ffcf38", "#f48bff")
SNOW = ("·", "*", "❄")
CODE = (
    "import random, time",
    "snow = ['*', '.', '❄']",
    "for branch in range(height):",
    "    lights = random.choice(colors)",
    "    print(tree[branch])",
    "time.sleep(0.12)  # ✨",
)


class ChristmasTree:
    def __init__(self, root):
        self.root = root
        self.root.title("ASCII Christmas Tree")
        self.root.configure(bg=BACKGROUND)
        self.root.geometry("480x780")
        self.root.minsize(360, 560)
        self.canvas = tk.Canvas(root, bg=BACKGROUND, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.tick = 0
        self.snowflakes = []
        self.draw()

    def draw(self):
        canvas = self.canvas
        width = max(canvas.winfo_width(), 360)
        height = max(canvas.winfo_height(), 560)
        canvas.delete("all")

        # Starry night background.
        for _ in range(max(45, width * height // 4600)):
            x, y = random.randrange(width), random.randrange(height)
            canvas.create_text(x, y, text=random.choice(("·", ".", "✧")),
                               fill=random.choice(("#28323a", "#46505a", "#d8e5ef")),
                               font=("Courier", random.choice((8, 9, 11))))

        center = width // 2
        tree_top = int(height * 0.10)
        code_top = int(height * 0.78)
        rows = max(14, int((code_top - tree_top) / 18))
        max_half = min(int(width * 0.43), rows * 9)
        canvas.create_text(center, tree_top, text="★" if self.tick % 6 < 3 else "✦",
                           fill="#ffdc4a", font=("Courier", 25, "bold"))

        glyphs = "0123456789abcdefxyz<>[]{};:"
        for row in range(rows):
            y = tree_top + 20 + row * ((code_top - tree_top - 46) / rows)
            half = max(7, int((row + 1) * max_half / rows))
            step = 10
            for x in range(center - half, center + half + 1, step):
                glyph = random.choice(glyphs)
                ink = GREENS[(row // 2 + x // 40 + self.tick // 4) % len(GREENS)]
                if random.random() < 0.075:
                    glyph, ink = random.choice(("●", "◆")), random.choice(LIGHTS)
                canvas.create_text(x, y, text=glyph, fill=ink,
                                   font=("Courier", 12, "bold"))

        trunk_y = tree_top + rows * ((code_top - tree_top - 46) / rows) + 22
        canvas.create_text(center, trunk_y, text="▌▐\n▌▐", fill="#9b6237",
                           font=("Courier", 18, "bold"), justify="center")

        # A steady snowfall drifts in front of the tree.
        if len(self.snowflakes) < max(35, width // 5):
            for _ in range(3):
                self.snowflakes.append([random.randrange(width), 0, random.choice(SNOW)])
        for flake in self.snowflakes:
            flake[0] = (flake[0] + random.choice((-1, 0, 0, 1))) % width
            flake[1] += random.randrange(3, 8)
            if flake[1] > height:
                flake[1] = 0
                flake[0] = random.randrange(width)
            canvas.create_text(flake[0], flake[1], text=flake[2], fill="#e5edf4",
                               font=("Courier", 10))

        # Scrolling source strip, like the code visible below the tree in the short.
        canvas.create_text(14, code_top, text="christmas_tree.py", anchor="nw",
                           fill="#69747c", font=("Courier", 10))
        for line in range(5):
            source = CODE[(self.tick // 5 + line) % len(CODE)]
            color = "#d4c16a" if "random" in source or "time" in source else "#9da9b2"
            canvas.create_text(14, code_top + 19 + line * 17,
                               text=f"{line + 1:>3}  {source}", anchor="nw",
                               fill=color, font=("Courier", 10))

        self.tick += 1
        self.root.after(120, self.draw)


if __name__ == "__main__":
    window = tk.Tk()
    ChristmasTree(window)
    window.mainloop()
