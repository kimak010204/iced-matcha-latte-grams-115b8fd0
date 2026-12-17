import os

RECIPE = (
    "Iced Matcha Latte (350 g total): Sift 4 g ceremonial matcha into a "
    "small bowl. Add 40 g water at 75°C — a 1:10 ratio, never boiling or "
    "it turns bitter — and whisk fast in a W/M motion for 20 seconds "
    "until glossy, foamy, and lump-free. Fill a glass with 114 g ice, "
    "pour in 180 g cold whole milk, and stir in 12 g honey or sugar "
    "syrup. Pour the matcha slowly over the back of a spoon so it layers "
    "green over white. Stir once, then drink."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
