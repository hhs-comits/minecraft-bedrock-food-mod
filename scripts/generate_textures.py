#!/usr/bin/env python3
"""Generate Minecraft-style pixel-art textures for the Food Mod (Burger Stand)."""

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RP_TEX = ROOT / "packs" / "RP" / "textures"
BP_DIR = ROOT / "packs" / "BP"
RP_DIR = ROOT / "packs" / "RP"


def draw_pixel_grid(grid: list[str], palette: dict[str, tuple[int, int, int, int]]) -> Image.Image:
    h = len(grid)
    w = len(grid[0])
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(grid):
        assert len(row) == w, f"Row {y} length {len(row)} != {w}"
        for x, ch in enumerate(row):
            if ch in palette:
                px[x, y] = palette[ch]
    return img


def make_burger(with_cheese: bool = False) -> Image.Image:
    palette = {
        ".": (0, 0, 0, 0),
        "O": (58, 32, 16, 255),      # dark outline
        "B": (217, 148, 67, 255),    # golden bun
        "b": (189, 118, 46, 255),    # shaded bun
        "H": (240, 179, 98, 255),    # bun highlight
        "S": (255, 241, 198, 255),   # sesame seed
        "L": (86, 176, 54, 255),     # lettuce
        "l": (56, 134, 34, 255),     # dark lettuce
        "T": (224, 52, 42, 255),     # tomato
        "C": (255, 206, 46, 255),    # cheddar cheese
        "c": (235, 168, 20, 255),    # cheese shade
        "M": (118, 62, 34, 255),     # beef patty
        "m": (84, 41, 21, 255),      # patty sear
    }
    if with_cheese:
        grid = [
            "................",
            "................",
            "....OOOOOOOO....",
            "..OOHHBBBBbbOO..",
            ".OHBBSBBBSBbbBO.",
            ".OBBBBBBBBBBbbO.",
            ".ObbbbbbbbbbbbO.",
            "OOLLTLLTTLLlLLOO",
            "OCCCCCCCCCCCCcCO",
            "OMMmMMCCcMMmMMMO",
            "OmmmmMmCmmmmmmmO",
            ".ObbbbbbbbbbbbO.",
            ".OBBBBBBBBBBbbO.",
            "..OObbbbbbbbOO..",
            "....OOOOOOOO....",
            "................",
        ]
    else:
        grid = [
            "................",
            "................",
            "....OOOOOOOO....",
            "..OOHHBBBBbbOO..",
            ".OHBBSBBBSBbbBO.",
            ".OBBBBBBBBBBbbO.",
            ".ObbbbbbbbbbbbO.",
            "OOLLlLLllLLlLLOO",
            "OOTTTTTTttttTTOO",
            "OMMmMMMMmMMmMMMO",
            "OmmmmMmmMmmmmmmO",
            ".ObbbbbbbbbbbbO.",
            ".OBBBBBBBBBBbbO.",
            "..OObbbbbbbbOO..",
            "....OOOOOOOO....",
            "................",
        ]
    return draw_pixel_grid(grid, palette)


def make_fries() -> Image.Image:
    palette = {
        ".": (0, 0, 0, 0),
        "O": (72, 24, 20, 255),      # outline
        "F": (250, 208, 62, 255),    # fry bright
        "f": (222, 168, 34, 255),    # fry shade
        "h": (255, 232, 122, 255),   # fry highlight
        "R": (214, 42, 34, 255),     # red carton
        "r": (168, 26, 22, 255),     # carton shade
        "Y": (255, 212, 56, 255),    # yellow stripe
    }
    grid = [
        "................",
        "....OO..OO......",
        "...OhFOOhFO.OO..",
        "..OOhFOhFffOhFO.",
        "..OhFffhFffhFfO.",
        ".OOhFffhFffhFfO.",
        ".ORhFffhFffhFRO.",
        ".ORROOOOOOOORRO.",
        ".ORRRRRRRRRRRrO.",
        "..ORRRRYYRRRRrO.",
        "..ORRRYYYYRRrO..",
        "..ORRRRYYRRRRrO.",
        "...ORRRRRRRRrO..",
        "...ORrrrrrrrO...",
        "....OOOOOOOO....",
        "................",
    ]
    return draw_pixel_grid(grid, palette)


def make_soda() -> Image.Image:
    palette = {
        ".": (0, 0, 0, 0),
        "O": (46, 46, 56, 255),      # outline
        "W": (244, 244, 248, 255),   # white lid/stripe
        "w": (205, 210, 220, 255),   # lid shade
        "R": (222, 42, 48, 255),     # red cup/straw
        "r": (172, 24, 32, 255),     # cup shade
        "B": (64, 178, 236, 255),    # cyan label stripe
        "H": (255, 130, 130, 255),   # highlight
    }
    grid = [
        ".........OOO....",
        "........ORWO....",
        "........OWO.....",
        ".......ORO......",
        "...OOOOOOOOOO...",
        "..OWWWWWWWWWwO..",
        "..OwwwwwwwwwwO..",
        "...ORHHRRRRRrO..",
        "...ORHHRRRRRrO..",
        "...OWWWWWWWWwO..",
        "...OBBBBBBBBBBO.",
        "...OWWWWWWWWwO..",
        "....ORHRRRRrO...",
        "....ORrrrrrO....",
        ".....OOOOOO.....",
        "................",
    ]
    return draw_pixel_grid(grid, palette)


def make_burger_stand_atlas() -> Image.Image:
    """Create a 64x64 texture atlas matching burger_stand.geo.json UV tiles."""
    atlas = Image.new("RGBA", (64, 64), (186, 138, 86, 255))
    d = ImageDraw.Draw(atlas)

    # Colors
    red = (214, 44, 36, 255)
    red_dark = (168, 28, 24, 255)
    cream = (250, 242, 228, 255)
    cream_shade = (224, 212, 194, 255)
    wood = (166, 114, 64, 255)
    wood_dark = (118, 76, 38, 255)
    wood_light = (194, 142, 86, 255)
    iron = (78, 82, 90, 255)
    iron_dark = (52, 54, 60, 255)
    iron_light = (112, 118, 128, 255)

    # Tile (0, 0) [16x16]: Front Counter Panel (red/white stripes + wood trim)
    for x in range(16):
        stripe = red if (x // 2) % 2 == 0 else cream
        d.line([(x, 0), (x, 15)], fill=stripe)
    # Wood top & bottom trim on front counter
    d.rectangle([0, 0, 15, 1], fill=wood_dark)
    d.rectangle([0, 14, 15, 15], fill=wood_dark)
    d.rectangle([0, 0, 0, 15], fill=wood_dark)
    d.rectangle([15, 0, 15, 15], fill=wood_dark)
    # Mini chalkboard menu plaque in center of front counter
    d.rectangle([3, 4, 12, 11], fill=wood_dark)
    d.rectangle([4, 5, 11, 10], fill=(42, 46, 44, 255))
    d.line([(5, 6), (10, 6)], fill=(255, 224, 90, 255))
    d.line([(5, 8), (9, 8)], fill=cream)
    d.line([(5, 9), (8, 9)], fill=cream_shade)

    # Tile (16, 0) [16x16]: Side/Back Counter Wood Planks
    d.rectangle([16, 0, 31, 15], fill=wood)
    for y in (0, 4, 8, 12, 15):
        d.line([(16, y), (31, y)], fill=wood_dark)
    for y in (1, 5, 9, 13):
        d.line([(17, y), (30, y)], fill=wood_light)
    d.rectangle([16, 0, 16, 15], fill=wood_dark)
    d.rectangle([31, 0, 31, 15], fill=wood_dark)

    # Tile (32, 0) [16x16]: Counter Top (wood prep on left + iron grill on right)
    d.rectangle([32, 0, 47, 15], fill=wood_light)
    d.rectangle([32, 0, 47, 15], outline=wood_dark)
    # Cutting board on left
    d.rectangle([34, 3, 38, 12], fill=cream)
    d.rectangle([34, 3, 38, 12], outline=wood)
    # Iron grill plate on right
    d.rectangle([40, 2, 46, 13], fill=iron)
    d.rectangle([40, 2, 46, 13], outline=iron_dark)
    for y in (4, 6, 8, 10, 12):
        d.line([(41, y), (45, y)], fill=iron_dark)
    # Little sizzling burger patty on the grill!
    d.rectangle([42, 5, 44, 7], fill=(122, 62, 34, 255))
    d.rectangle([42, 9, 44, 11], fill=(122, 62, 34, 255))

    # Tile (48, 0) [16x16]: Awning Top (Red & White Stripes)
    for x in range(48, 64):
        stripe = red if ((x - 48) // 2) % 2 == 0 else cream
        d.line([(x, 0), (x, 15)], fill=stripe)
    # Subtle depth shading on awning stripes
    for x in range(48, 64):
        if ((x - 48) % 2) == 1:
            shade = red_dark if ((x - 48) // 2) % 2 == 0 else cream_shade
            d.point((x, 15), fill=shade)

    # Tile (0, 16) [16x16]: Awning Front Flap & Valance
    for x in range(16):
        stripe = red if (x // 2) % 2 == 0 else cream
        d.line([(x, 16), (x, 30)], fill=stripe)
        shade = red_dark if (x // 2) % 2 == 0 else cream_shade
        d.point((x, 31), fill=shade)
    d.line([(0, 23), (15, 23)], fill=red_dark)

    # Tile (16, 16) [16x16]: Support Posts (Dark Oak)
    d.rectangle([16, 16, 31, 31], fill=wood_dark)
    for x in range(17, 31, 2):
        d.line([(x, 16), (x, 31)], fill=wood)

    # Tile (32, 16) [16x16]: Burger Sign Board (Yellow/Red backdrop + pixel burger)
    d.rectangle([32, 16, 47, 31], fill=(255, 214, 74, 255))
    d.rectangle([32, 16, 47, 31], outline=red)
    burger_icon = make_burger(with_cheese=True)
    atlas.paste(burger_icon, (32, 16), burger_icon)

    # Tile (48, 16) [16x16]: Counter Lip / Sign Trim
    d.rectangle([48, 16, 63, 31], fill=cream)
    d.rectangle([48, 16, 63, 31], outline=wood_dark)
    d.line([(48, 19), (63, 19)], fill=red)

    return atlas


def make_pack_icon() -> Image.Image:
    """Create a 128x128 pixel-art pack icon featuring a mini Burger Stand & Burger."""
    base = Image.new("RGBA", (16, 16), (112, 188, 240, 255))
    d = ImageDraw.Draw(base)
    # Grass ground
    d.rectangle([0, 13, 15, 15], fill=(92, 168, 62, 255))
    # Red & white awning at top
    for x in range(1, 15):
        c = (214, 44, 36, 255) if (x // 2) % 2 == 0 else (250, 242, 228, 255)
        d.line([(x, 1), (x, 3)], fill=c)
    d.line([(1, 4), (14, 4)], fill=(168, 28, 24, 255))
    # Posts
    d.line([(2, 5), (2, 12)], fill=(118, 76, 38, 255))
    d.line([(13, 5), (13, 12)], fill=(118, 76, 38, 255))
    # Counter
    d.rectangle([2, 10, 13, 13], fill=(214, 44, 36, 255))
    d.line([(1, 9), (14, 9)], fill=(250, 242, 228, 255))
    # Center cheeseburger floating above counter
    burger = make_burger(with_cheese=True).resize((10, 10), Image.Resampling.NEAREST)
    base.paste(burger, (3, 3), burger)
    return base.resize((128, 128), Image.Resampling.NEAREST)


def main() -> None:
    (RP_TEX / "blocks").mkdir(parents=True, exist_ok=True)
    (RP_TEX / "items").mkdir(parents=True, exist_ok=True)

    make_burger_stand_atlas().save(RP_TEX / "blocks" / "burger_stand.png")
    make_burger(with_cheese=False).save(RP_TEX / "items" / "burger.png")
    make_burger(with_cheese=True).save(RP_TEX / "items" / "cheeseburger.png")
    make_fries().save(RP_TEX / "items" / "fries.png")
    make_soda().save(RP_TEX / "items" / "soda.png")

    icon = make_pack_icon()
    icon.save(BP_DIR / "pack_icon.png")
    icon.save(RP_DIR / "pack_icon.png")
    print("Generated all textures and pack icons successfully.")


if __name__ == "__main__":
    main()
