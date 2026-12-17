"""Write the router's one-line confession to /output/entry.txt."""

import os

ENTRY = (
    "I fake my death at 11:47, right as the murderer lifts the knife, "
    "because that's the only time you crawl behind the TV, cradle me in "
    "both hands, blow the dust off my vents and whisper 'please' "
    "\u2014 ten seconds unplugged is my only vacation."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
