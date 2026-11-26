"""Write a one-line museum placard for an office object.

The placard treats an ordinary sticky note as an ancient
artifact, in the dry voice of a museum curator: catalogue
date, material, and a small imagined provenance.
The program writes exactly that one line to /output/entry.txt.
"""

import os

# The entry: a sticky note, catalogued as if dug from a lost civilisation.
# "Peeled" keeps the object's own verb: the note was taken off a screen.
ENTRY = "Sticky note, c. 2003. Paper and weak adhesive, in a fading hand. Peeled from a monitor, reminding its owner to call his own mother."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
