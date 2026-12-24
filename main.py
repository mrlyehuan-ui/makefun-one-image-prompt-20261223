"""One image prompt that always works.

Replace [subject] with anything — a cat, a lighthouse, your grandma —
and the small red umbrella plus golden-hour light carry the frame:
one saturated accent against warm backlight, instant story.
Works for portraits, products, pets and places alike.
"""

PROMPT = (
    "[subject] beside a small red umbrella, "
    "golden-hour light, cinematic, ultra-detailed"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROMPT + "\n")
    print(PROMPT)


if __name__ == "__main__":
    main()
