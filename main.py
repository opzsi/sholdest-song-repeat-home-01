"""Write the one-line entry: eleven years, same song, same walk home."""

import os

ENTRY = (
    "'This Must Be the Place' by Talking Heads, eleven years on repeat: "
    "I restart it two streets from home so 'home is where I want to be' "
    "lands as my key turns in the door."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
