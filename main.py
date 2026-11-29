"""News-image entry: copy the bundled front page to the output file.

The image is the entry: 'THE WORLD, IN FOCUS', a front page summing up
29 November 2026 in 9 verified headlines (LA quake 5.0, Black Friday
$13.1bn record, Netanyahu rotation offer, World Liberty token -50%,
Myanmar strikes, Iran/Starlink, Riyadh intercepts, chess Game 4 draw,
Taiwan elections). Runs with no network and writes identical bytes on
every run: it only copies a file that is already in this repository.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

with open(SRC, "rb") as f:
    data = f.read()

if not data.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("entry.png is not a PNG (bad magic bytes)")
if len(data) > 1048576:
    raise SystemExit(f"entry.png is {len(data)} bytes (max 1048576)")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "wb") as f:
    f.write(data)
print(f"wrote {OUT}: {len(data)} bytes")
