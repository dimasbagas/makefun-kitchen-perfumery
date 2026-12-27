"""Midnight Counter - a kitchen perfumery recipe entry."""

import os

ENTRY = "Midnight Counter (30ml): 18g perfumer's alcohol, 3g vanilla tincture, 2g coffee absolute, 1.5g jasmine sambac, 1g orange blossom, 0.8g pear ester, 0.4g pink pepper, 1.2g patchouli, 1.1g cedar. Add pepper+pear to alcohol, then florals, then coffee, vanilla, patchouli, cedar. Shake daily, macerate 21 days dark, chill 48h, filter. Patch test inner elbow 24h; avoid sun on sprayed skin."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
