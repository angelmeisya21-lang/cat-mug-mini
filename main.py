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
    # Fail loudly rather than submit a picture the scorer would refuse:
    # the brief wants one whole JPEG of at most 1 MiB.
    size = os.path.getsize(SRC)
    with open(SRC, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit(f"{SRC} is not a JPEG (magic {magic.hex()})")
    if size > 1024 * 1024:
        raise SystemExit(f"{SRC} is {size} bytes, over the 1 MiB scorer limit")
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
