import os
import shutil
from pathlib import Path

# Sofa fluff denial contingency: a hamster in a stuffing wig and
# beard raises both paws in denial beside a shocked clean cat.
# Thumbnail-readable: hamster, fluff costume, accused cat,
# denial gesture readable without zooming in.
def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "cartoon.jpg"
    if not src.exists():
        raise FileNotFoundError("cartoon.jpg missing beside main.py")
    if src.stat().st_size > 1024 * 1024:
        raise ValueError("image must stay under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
