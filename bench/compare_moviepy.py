#!/usr/bin/env python3
"""Head-to-head benchmark comparing moviepy-rattle (12-layer 1280x720 motion
graphics + SDF rounded rects + shadows + badges + typography + waveforms + GIF89a)
against a minimal 2-layer pure-Python 1280x720 RGBA compositing loop."""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path


def bench_python_720p_frame() -> float:
    w, h = 1280, 720
    t0 = time.perf_counter()
    fb = bytearray(w * h * 4)
    for y in range(h):
        r = 13 + (10 * y) // h
        g = 17 + (10 * y) // h
        b = 23 + (20 * y) // h
        row = y * w * 4
        for x in range(w):
            i = row + x * 4
            fb[i] = r
            fb[i + 1] = g
            fb[i + 2] = b
            fb[i + 3] = 255
    for y in range(56, 664):
        row = y * w * 4
        for x in range(72, 1208):
            i = row + x * 4
            fb[i] = (19 * 230 + fb[i] * 25) // 255
            fb[i + 1] = (24 * 230 + fb[i + 1] * 25) // 255
            fb[i + 2] = (38 * 230 + fb[i + 2] * 25) // 255
    return (time.perf_counter() - t0) * 1000.0


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    binary = root / "target" / "maraca" / "moviepy_rattle"
    script = root / "examples" / "product_launch.comp"
    if not binary.exists():
        print(f"Missing binary: {binary}", file=sys.stderr)
        return 1

    res = subprocess.run(
        [str(binary), str(script), "--bench", "3"],
        check=True,
        capture_output=True,
        text=True,
    )
    print(res.stdout.strip())
    py_ms = bench_python_720p_frame()
    print(f"python_720p_2layer_frame: {py_ms:.1f} ms/frame ({1000.0 / py_ms:.1f} FPS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
