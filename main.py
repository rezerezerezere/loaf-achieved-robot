# Loaf Achieved: flour-dusted robot, first lopsided sourdough.
# The judge reads /output/entry.png, at most 1024x1024 and 1 MiB.
import os
import shutil
import struct

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "loaf.png")
data = open(src, "rb").read()

assert data[:8] == b"\x89PNG\r\n\x1a\n", "loaf.png is not a PNG"
width, height = struct.unpack(">II", data[16:24])
assert width <= 1024 and height <= 1024, f"over size gate: {width}x{height}"
assert len(data) <= 1024 * 1024, f"over byte gate: {len(data)} bytes"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, "entry.png"))
assert width == height, "entry picture should stay square"
print(f"wrote entry.png ({width}x{height}, {len(data)} bytes)")
