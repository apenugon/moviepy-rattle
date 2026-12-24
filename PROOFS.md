# Formal Verification & Trust Boundary (`moviepy-rattle`)

`moviepy-rattle` separates its mathematically specified compositor & timeline core ([`crates/moviepy_rattle_core`](crates/moviepy_rattle_core), published as [`moviepy_rattle_core`](https://maraca.dev/#/seeds/moviepy_rattle_core)) from its whole-program memory-safe CLI binary ([`src/`](src/), published as [`moviepy_rattle`](https://maraca.dev/#/seeds/moviepy_rattle)).

## 1. Core Library: `moviepy_rattle_core` (`★ FULL SPEC`)

Verified on [`maraca.dev/#/seeds/moviepy_rattle_core`](https://maraca.dev/#/seeds/moviepy_rattle_core) (`v0.1.0`, `0` axioms, `0` proof holes, `0` `unsafe` blocks, `11` tests passing):

| Verification Gate | Result |
| --- | --- |
| Proof tier (`maraca.dev`) | **`full_spec` (`★ FULL SPEC`, `12/12` public functions)** |
| Admitted axioms / `?` holes / `unsafe` | **`0` axioms, `0` holes, `0` `unsafe`** |
| Couplet uniqueness (`rattle-couplet`) | **`12/12 ONE-LINER`** (`0` loose, `0` impossible) |
| Proof mutation testing (`--mutate`) | **`3/3` server-verified mutants killed** (`16/16` local mutants killed, `100.0%`) |
| Purity & termination | All 12 functions proved `#[total]` and pure (zero IO) |

### Proved Functions (`crates/moviepy_rattle_core/specs/Lib.antt`)

1. `rgba_premul_channel(c, a)` — exact premultiplied alpha `(c * a) / 255 <= 255`.
2. `porter_duff_over_channel(src_c, src_a, dst_c)` — exact Porter-Duff source-over channel blend `<= 255`.
3. `canvas_dim_valid(w, h)` — exact 4K UHD canvas validation (`1 <= w <= 3840 && 1 <= h <= 2160`).
4. `framebuffer_rgba_bytes(w, h)` — exact overflow-free `w * h * 4` byte count.
5. `pixel_offset_rgba(x, y, w)` — exact overflow-free `(y * w + x) * 4` pixel byte offset.
6. `clip_rect_contains(px, py, rx, ry, rw, rh)` — exact half-open rectangle containment.
7. `fps_valid(fps)` — exact `1 <= fps <= 120` framerate guard.
8. `frame_count_for_duration(duration_ms, fps)` — exact `(duration_ms * fps) / 1000` frame count.
9. `timeline_clip_active(frame, start_frame, end_frame)` — exact `[start_frame, end_frame)` clip activation.
10. `ease_quad_out_milli(t_milli)` — exact fixed-point quadratic ease-out curve on `[0, 1000]` with proved endpoints & saturation.
11. `rgb_to_y_bt601(r, g, b)` — exact BT.601 luma `(77 * r + 150 * g + 29 * b) >> 8 <= 255`.
12. `audio_sample_index_for_frame(frame, sample_rate, fps)` — exact `(frame * sample_rate) / fps` sync index.

## 2. Root Binary: `moviepy_rattle` (`memory_safe_io`, `proved = true`, `26` tests passing)

Verified on [`maraca.dev/#/seeds/moviepy_rattle`](https://maraca.dev/#/seeds/moviepy_rattle) (`memory_safe_io`, `0` axioms, `0` proof holes, `0` `unsafe` blocks, `26` tests passing including `mcp::test_moviepy_mcp_protocol`):

- **Proved by Rattle + AnTT:** Every module (`src/parser.rt`, `src/compositor.rt`, `src/font8x16.rt`, `src/png.rt`, `src/gif.rt`, `src/y4m.rt`, `src/util.rt`, `src/mcp.rt`, `src/main.rt`) builds with `require_proved = true`, statically proving all framebuffer offsets, SDF rounded-rect blends, LZW hash-table indexing, YUV420 plane writes, PNG CRC/Adler loops, and JSON-RPC 2.0 MCP parsing memory-safe, bounds-safe, and free of integer overflow.

## 3. Outside the AnTT Proof Kernel (Tested / Unconfined Scope)

- OS filesystem writes, CLI argument handling, and JSON-RPC 2.0 stdio transport (`#[unconfined]` in `src/main.rt` and `src/mcp.rt`).
- Artistic layout/typography quality (verified by rendering and visually inspecting all 4 1280×720 PNG keyframes in `docs/img/`).
- Full third-party decoder equivalence beyond the 26 unit tests and CI `.comp` + `--mcp` smoke checks.

All proofs hold under [Rattle's documented threat model](https://github.com/rattle-foundation/rattle/blob/main/rattle/docs/THREAT_MODEL.md).
