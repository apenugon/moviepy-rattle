# moviepy-rattle

**Zero-FFmpeg, zero-Python, formally verified declarative motion-graphics & short-form video compositor + native MCP server** in one static x86-64 Linux binary written in [Rattle](https://github.com/rattle-foundation/rattle) + AnTT.

Turn declarative `.comp` timeline scripts into **1280×720 / 1080p / 4K RGBA motion graphics** — multi-stop gradients, anti-aliased SDF rounded cards with drop shadows, pill badges, crisp bitmap typography, karaoke captions, broadcast lower-thirds, progress bars, and animated audio waveforms — exporting directly to **PNG keyframes, animated GIF89a (LZW), and standard `YUV4MPEG2` (`.y4m`) video streams** at **69 FPS (`14.5 ms/frame`)** with zero Python, Pillow, MoviePy, Chromium, or FFmpeg required.

[![Built with maraca](https://img.shields.io/badge/built%20with-maraca-f5b82e)](https://github.com/apenugon/maraca)
[![maraca.dev moviepy_rattle_core proof](https://maraca.dev/badge/moviepy_rattle_core.svg)](https://maraca.dev/#/seeds/moviepy_rattle_core)
[![maraca.dev moviepy_rattle_core couplet](https://maraca.dev/badge/moviepy_rattle_core-couplet.svg)](https://maraca.dev/#/seeds/moviepy_rattle_core)
[![maraca.dev moviepy_rattle proof](https://maraca.dev/badge/moviepy_rattle.svg)](https://maraca.dev/#/seeds/moviepy_rattle)

---

## Live Rendered Output (100% Pure Rattle 1280×720 PNGs & GIF)

Every frame below was composited and encoded directly by `./moviepy_rattle` with zero external libraries:

| SaaS Product Launch | Podcast Audiogram |
| :---: | :---: |
| ![Product Launch 720p](docs/img/demo_launch.png) | ![Podcast Audiogram 720p](docs/img/demo_podcast.png) |

| Benchmark Telemetry Card | Karaoke Captions Social Clip |
| :---: | :---: |
| ![Benchmark Telemetry 720p](docs/img/demo_benchmark.png) | ![Karaoke Captions 720p](docs/img/demo_karaoke.png) |

---

## Install & Quickstart

### Option 1: Prebuilt Static Linux Binary (zero dependencies)

```bash
curl -fsSL https://github.com/apenugon/moviepy-rattle/releases/latest/download/moviepy-rattle-x86_64-linux -o moviepy-rattle
chmod +x moviepy-rattle
./moviepy-rattle examples/product_launch.comp --keyframe out.png --keyframe-ms 2200
./moviepy-rattle examples/product_launch.comp -o launch.y4m
```

### Use as a Native MCP Server (`--mcp`, zero FFmpeg / Python / Node)

`moviepy-rattle --mcp` speaks newline-delimited JSON-RPC 2.0 over stdio (MCP `2024-11-05` / `2025-03-26`) and exposes `render_composition` (`.png`, `.gif`, `.y4m` + optional keyframe PNG) and `validate_composition`:

```json
{
  "mcpServers": {
    "moviepy-rattle": {
      "command": "/path/to/moviepy-rattle-x86_64-linux",
      "args": ["--mcp"]
    }
  }
}
```

### Option 2: Install from Source via `maraca`

```bash
maraca install moviepy_rattle
# or add the verified core crate with upstream cargo-rattle (built-in maraca index):
cargo rattle add moviepy_rattle_core --index maraca
moviepy_rattle examples/podcast_clip.comp --keyframe audiogram.png --keyframe-ms 1600
```

### CLI Usage

```text
moviepy_rattle <script.comp> [-o out.y4m|out.gif|out.png] [--keyframe OUT.png] [--keyframe-ms N] [--bench N] [--check] [--help]
```

---

## Benchmarks

Measured on AMD Ryzen Threadripper PRO 9955WX (`o3 = true`, static x86-64 ELF, `bench/compare_moviepy.py`):

| Workload (1280×720) | Frame Time | Throughput | Notes |
| --- | :---: | :---: | --- |
| **`moviepy-rattle` (full 12-layer scene + GIF89a LZW)** | **14.5 ms/frame** | **69.0 FPS** | 72 frames rendered + quantized + LZW-encoded in `1.04 s` |
| Pure Python 2-layer gradient+rect baseline | 366.2 ms/frame | 2.7 FPS | No rounded SDF, shadows, text, waveforms, or GIF encoder |
| **Speedup** | **25.2× faster** | — | Single 231 KB binary, zero runtime dependencies |

Core compositor & timeline math microbenchmarks (`0.51–2.22 ns/op`) are published live on [maraca.dev/#/seeds/moviepy_rattle_core](https://maraca.dev/#/seeds/moviepy_rattle_core).

---

## Formal Verification Scope (Honest Accounting)

See [PROOFS.md](PROOFS.md) for the complete trust boundary:

- **`crates/moviepy_rattle_core` (`★ FULL SPEC`, 12/12 `#[total]` public functions, 0 axioms, 0 holes):**
  - 100% value-level AnTT specification equivalence (`specs/Lib.antt` + `proofs/Lib.antt`)
  - **Couplet uniqueness:** `12/12 ONE-LINER` (`0` loose, `0` impossible) via `notrabbits/rattle-couplet`
  - **Proof mutation testing:** `16/16` local mutants killed (`100.0%`)
  - Proves premultiplied RGBA (`rgba_premul_channel`), Porter-Duff source-over (`porter_duff_over_channel`), 4K canvas & framebuffer offset math (`canvas_dim_valid`, `framebuffer_rgba_bytes`, `pixel_offset_rgba`), clip containment (`clip_rect_contains`), FPS/duration/timeline window math, fixed-point quadratic ease-out (`ease_quad_out_milli`), BT.601 luma (`rgb_to_y_bt601`), and audio sample indexing (`audio_sample_index_for_frame`).
- **Root `moviepy_rattle` binary (`proved = true`, 0 axioms, 0 holes, 26/26 tests):**
  - Formally proved memory-safe, bounds-safe, and free of undefined behavior across `.comp` parsing, RGBA compositing, SDF anti-aliasing, typography blitting, PNG/GIF89a/YUV4MPEG2 encoding, and JSON-RPC 2.0 MCP server handling.
  - Visual aesthetics and OS filesystem IO (`#[unconfined]`) are outside the AnTT kernel and verified by tests + visual inspection of rendered PNGs.

---

## License

Apache-2.0 — see [LICENSE](LICENSE).
