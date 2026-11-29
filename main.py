"""News-image entry: copy the bundled front page to the output file.

The image is the entry: 'THE WORLD, IN FOCUS', a front page summing up
29 November 2026 in 9 verified headlines (LA quake 5.0, Black Friday
$13.1bn record, Netanyahu rotation offer, World Liberty token -50%,
Myanmar strikes, Iran/Starlink, Riyadh intercepts, chess Game 4 draw,
Taiwan elections). Runs with no network and writes identical bytes on
every run: it only copies a file that is already in this repository.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    if not os.path.isfile(SRC):
        fail(f"bundled source image missing: {SRC} (expected entry.png "
             "next to main.py)")
    with open(SRC, "rb") as f:
        data = f.read()

    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        fail("entry.png is not a PNG (bad magic bytes)")
    if len(data) > 1048576:
        fail(f"entry.png is {len(data)} bytes (max 1048576)")

    try:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "wb") as f:
            f.write(data)
    except OSError as exc:
        # A read-only or otherwise unusable output location should fail
        # with a clear message naming the path, not a raw traceback.
        fail(f"cannot write output {OUT}: {exc}")

    # Verify the copy byte-for-byte before reporting success, so a
    # truncated or failed write is never mistaken for a good entry.
    with open(OUT, "rb") as f:
        written = f.read()
    if written != data:
        fail(f"output verification failed: {OUT} differs from {SRC} "
             f"({len(written)} bytes written, {len(data)} expected)")
    print(f"wrote {OUT}: {len(data)} bytes (verified)")


if __name__ == "__main__":
    main()
