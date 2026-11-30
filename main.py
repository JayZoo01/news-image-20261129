"""make.fun bounty news-image-20261129.

Sum up 29 November 2026's world news in one image.
The program writes one image to /output/entry.png.
It is deterministic: it decodes the bundled entry.png.b64 (the
1024x1024 PNG, base64 text so the repository holds only text files),
so two runs write the same bytes. No network access.
"""
import base64
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    b64_path = os.path.join(here, "entry.png.b64")
    if os.path.exists(b64_path):
        with open(b64_path, "r", encoding="utf-8") as f:
            data = base64.b64decode("".join(f.read().split()))
        with open(dst, "wb") as out:
            out.write(data)
    else:
        shutil.copyfile(os.path.join(here, "entry.png"), dst)
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
