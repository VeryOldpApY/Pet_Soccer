# Génère la planche du gros bouton « partie rapide » de l'écran en ligne (512x256 RGBA) : la pilule jaune des menus
# (P_Menu.png), normale et survolée, passée en vert en gardant son relief, et agrandie deux fois pour rester nette sur
# un bouton plus grand que les autres. Les rectangles (RECTS) sont repris par mods/ui/make_online_scr.py.
# Usage : python mods/art/make_quick_button.py  ->  mods/data/Data/Menu/P_MenuQuick.png
import os

from PIL import Image

from make_back_buttons import SRC, recolor
import make_back_buttons

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "Data", "Menu", "P_MenuQuick.png")
SIZE = (512, 256)
HUE = 120.0 / 360      # vert
SCALE = 2
# rectangle source dans P_Menu.png (x1, y1, x2, y2, comme dans les .scr) -> coin haut-gauche dans la planche
COPIES = {
    "idle": ((801, 1, 1000, 47), (2, 2)),
    "highlight": ((203, 946, 402, 992), (2, 130)),
}
RECTS = {name: (dx, dy, dx + (r[2] - r[0]) * SCALE, dy + (r[3] - r[1]) * SCALE) for name, (r, (dx, dy)) in COPIES.items()}


def main():
    make_back_buttons.HUE = HUE
    src = Image.open(SRC).convert("RGBA")
    out = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    for (x1, y1, x2, y2), (dx, dy) in COPIES.values():
        piece = src.crop((x1, y1, x2, y2))
        piece = piece.resize(((x2 - x1) * SCALE, (y2 - y1) * SCALE), Image.LANCZOS)
        out.paste(recolor(piece), (dx, dy))
    out.save(OUT)
    print(os.path.normpath(OUT), RECTS)


if __name__ == "__main__":
    main()
