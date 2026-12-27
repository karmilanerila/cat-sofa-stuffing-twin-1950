"""Write the single entry image: an innocent cat and its stuffing twin."""
import shutil
from pathlib import Path

src = Path(__file__).with_name("entry.jpg")
dst = Path("/output/entry.png")
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, dst)
