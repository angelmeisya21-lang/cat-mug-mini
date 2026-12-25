"""Entry for the make.fun Mini: The Cat Clearly Did Not Knock Over That Mug.

Writes the square picture (cat.jpg, 1024x1024 JPEG) to /output/entry.png,
which the scorer accepts as a whole JPEG of at most 1 MiB.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.jpg")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main() -> None:
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
