import os, shutil
os.makedirs("/output", exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
assert open(src, "rb").read(8) == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
shutil.copyfile(src, "/output/entry.png")
