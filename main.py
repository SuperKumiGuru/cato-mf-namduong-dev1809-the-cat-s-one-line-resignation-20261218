"""Entry for The Cat's One-Line Resignation Letter."""
# A formal resignation letter from house cat citing food-bowl neglect and nightly quality checks as grounds for departure.

import os


def main():
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(
            "Pursuant to clause 7 — I step down as house cat after eighteen years of three a.m. quality checks and food-bowl neglect. Severance: all treats."
        )


if __name__ == "__main__":
    main()
