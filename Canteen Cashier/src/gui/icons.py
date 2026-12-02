import tkinter as tk

CART_PIXELS = (
    "................",
    "XX..............",
    ".XX.............",
    "..X.............",
    "..XXXXXXXXXXXXXX",
    "...XXXXXXXXXXXX.",
    "...XXXXXXXXXXXX.",
    "....XXXXXXXXXX..",
    "....XXXXXXXXXX..",
    "....X...........",
    "....X...........",
    "....XXXXXXXXXXX.",
    "................",
    ".....XX.....XX..",
    ".....XX.....XX..",
    "................",
)


def make_icon(master, pixels, color: str) -> tk.PhotoImage:
    """Buat PhotoImage dari pola piksel; 'X' = berwarna, '.' = transparan."""
    image = tk.PhotoImage(master=master, width=len(pixels[0]), height=len(pixels))
    for y, row in enumerate(pixels):
        for x, pixel in enumerate(row):
            if pixel == "X":
                image.put(color, to=(x, y, x + 1, y + 1))
    return image


def make_cart_icon(master, color: str) -> tk.PhotoImage:
    return make_icon(master, CART_PIXELS, color)
