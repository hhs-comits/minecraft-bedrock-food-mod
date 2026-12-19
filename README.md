# Minecraft Bedrock Food Mod — Burger Stand

A Minecraft Bedrock Edition (Mobile — iOS & Android, plus Windows/Console) Add-On that adds a **placeable Burger Stand** and classic fast-food items (**Classic Burger**, **Cheeseburger**, **Crispy Fries**, and **Fizzy Soda**) with zero experimental toggles required.

## What's Included

### Burger Stand (`foodmod:burger_stand`)
- Custom 3D stall model with a red-and-white striped awning, wooden counter, iron grill top, and rooftop burger sign.
- Rotates automatically to face you when placed.
- Acts as a custom **Burger Stand crafting station** — tap it to open the Burger Stand crafting menu!

**Crafting Recipe (Crafting Table):**
```text
[ Red Wool ] [ White Wool     ] [ Red Wool ]
[ Stick    ] [ Iron Ingot     ] [ Stick    ]
[ Planks   ] [ Crafting Table ] [ Planks   ]
```

### Custom Food Items
All food items can be crafted at the **Burger Stand** (or on a regular Crafting Table):

| Item | ID | Hunger Restored | Recipe |
| :--- | :--- | :---: | :--- |
| **Classic Burger** | `foodmod:burger` | 8 (4 shanks) | Bread + Cooked Beef + Bread (vertical) |
| **Cheeseburger** | `foodmod:cheeseburger` | 10 (5 shanks) | Classic Burger + Milk Bucket |
| **Crispy Fries** | `foodmod:fries` | 5 (2.5 shanks) | 2 Baked Potatoes + Paper (yields 2) |
| **Fizzy Soda** | `foodmod:soda` | 3 (1.5 shanks, drinkable anytime) | Glass Bottle + Sugar + Sweet Berries |

---

## How to Install on Minecraft Mobile (iOS & Android)

1. Download [`dist/minecraft-bedrock-food-mod.mcaddon`](dist/minecraft-bedrock-food-mod.mcaddon) onto your phone.
2. Tap the `.mcaddon` file in your **Files** app (iOS) or **File Manager** (Android) and choose **Open in Minecraft**.
3. Minecraft will automatically import both the **Behavior Pack** and **Resource Pack**.
4. Create a new world (or edit an existing one), go to **Behavior Packs**, and activate **Food Mod - Burger Stand (BP)** (the Resource Pack activates automatically).
5. Play! Find the Burger Stand in the **Construction** tab (Creative) or craft it in Survival.

> **Requires:** Minecraft Bedrock Edition **1.21.0+** (no experimental toggles required).

---

## Project Structure

```text
├── packs/
│   ├── BP/                         # Behavior Pack
│   │   ├── manifest.json
│   │   ├── blocks/burger_stand.json
│   │   ├── items/                  # burger, cheeseburger, fries, soda
│   │   └── recipes/                # crafting recipes
│   └── RP/                         # Resource Pack
│       ├── manifest.json
│       ├── blocks.json
│       ├── models/blocks/burger_stand.geo.json
│       ├── texts/en_US.lang
│       └── textures/               # block atlas & item icons
├── scripts/
│   ├── generate_textures.py        # regenerates pixel-art PNG textures
│   └── build.py                    # validates JSON/assets & builds .mcaddon
└── dist/
    └── minecraft-bedrock-food-mod.mcaddon
```

## Building Locally

```bash
python3 scripts/generate_textures.py
python3 scripts/build.py
```
