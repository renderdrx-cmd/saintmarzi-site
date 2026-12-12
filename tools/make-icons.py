#!/usr/bin/env python3
"""Draw the site icons: a lowercase s on a grey ground. No dependencies.

The glyph polygon lives in tools/s-outline.txt (tools/extract-s.py made it).

    python3 tools/make-icons.py

Writes public/icon.png and public/favicon.ico.
"""
import os
import struct
import zlib

GROUND = (0x8A, 0x8A, 0x8A)
GLYPH = (0x11, 0x11, 0x11)
SS = 4  # supersampling, per axis

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "public")


def outline():
    points = []
    with open(os.path.join(HERE, "s-outline.txt")) as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            x, y = line.split()
            points.append((float(x), float(y)))
    return points


def coverage(poly, size):
    """Fill the polygon and return a size x size coverage map in 0..1."""
    cov = [[0.0] * size for _ in range(size)]
    rows = size * SS
    for j in range(rows):
        y = (j + 0.5) / rows
        xs = []
        for i, p in enumerate(poly):
            q = poly[(i + 1) % len(poly)]
            y1, y2 = p[1], q[1]
            if y1 == y2:
                continue
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(p[0] + (y - y1) * (q[0] - p[0]) / (y2 - y1))
        xs.sort()
        row = cov[j // SS]
        for k in range(0, len(xs) - 1, 2):
            a = max(xs[k], 0.0) * size
            b = min(xs[k + 1], 1.0) * size
            if b <= a:
                continue
            for px in range(int(a), min(int(b), size - 1) + 1):
                span = min(b, px + 1.0) - max(a, float(px))
                if span > 0:
                    row[px] += span / SS
    return cov


def png(size, raw):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


def render(size):
    cov = coverage(outline(), size)
    data = bytearray()
    for y in range(size):
        data.append(0)  # filter: none
        for x in range(size):
            a = min(max(cov[y][x], 0.0), 1.0)
            data.extend(int(round(g + (GLYPH[i] - g) * a)) for i, g in enumerate(GROUND))
    return png(size, bytes(data))


def ico(images):
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = 6 + 16 * len(images)
    entries, blobs = b"", b""
    for size, data in images:
        entries += struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
        blobs += data
    return header + entries + blobs


def main():
    os.makedirs(OUT, exist_ok=True)
    for size, name in ((192, "icon.png"),):
        with open(os.path.join(OUT, name), "wb") as handle:
            handle.write(render(size))
    with open(os.path.join(OUT, "favicon.ico"), "wb") as handle:
        handle.write(ico([(size, render(size)) for size in (16, 32, 48)]))
    print("wrote public/icon.png and public/favicon.ico")


if __name__ == "__main__":
    main()
