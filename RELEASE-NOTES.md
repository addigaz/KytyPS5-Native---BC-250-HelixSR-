# KytyPS5 Native BC-250 0.1.1

Version 0.1.1 makes the Helix hand-off faster, moves more games onto the consolidated backend, and bundles verified
cheats.

## What's new

- **Faster Helix hand-off.**
  - The helper's GPU job starts as soon as the game's work before it ends.
  - The rest of the frame waits for that job in the kernel instead of on the CPU.
  - In GTA VI this cut the time the game waits around HelixSR from 7.9 to 6.9 ms per frame. The worst 10 seconds
    went from 24.6 to 28.6 fps.
  - Both parts switch themselves off when they can't be used, and `KYTYPS5_HLX_EARLY=0` turns them off.
- **More games on the consolidated backend.** ASTRO BOT and Ghost of Yōtei now run Helix and frame generation on the
  same backend as GTA VI. That brings the faster hand-off, KYL4 archives, native ray tracing, activity launches and the
  same fixes everywhere.
  - ASTRO BOT keeps its elapsed-time fix.
  - Marvel's Wolverine and Demon's Souls keep 0.1.0's backend for Helix until they are verified on the new one.
  - `KYTYPS5_LEGACY_UPSCALER_BACKEND=1` puts every game on 0.1.0's backend; `=0` puts every game on the new one.
- **Cheats included.** Every tested game has a bundled cheat file, all entries off. Turn them on in the launcher's Cheats
  tab, or with PS / F10 in game, then restart the game.

  | Game | Entries |
  |---|---|
  | Demon's Souls | 8 |
  | Marvel's Wolverine | 12, incl. 60 FPS |
  | ASTRO BOT | 7, incl. the non-RT renderer and texture-memory options |
  | Ghost of Yōtei | 11 |
  | GTA VI | 36, incl. 60/40 FPS, no vignette, no depth of field, no lens flare, weather fix |

  - Every write was checked against the game's executable.
  - Entries that wouldn't apply, would collide with another entry, or would override the launcher's resolution
    presets are left out.
  - Updates keep your on/off choices and your own entries, and back up the previous file to `_Patches/.backup`.
  - A patch file in another format, such as VI-Patch, is left as it is; the bundle goes next to it as `.json.new`.
  - Sources: TeeKay87/HEN-Cheats-Collection, KytyPS5-Modules and our own ports. Authors are credited in each entry.
- **Upstream fixes:**
  - A gamepad remap no longer closes the game.
  - No more one-second SDL pad stalls.
  - Game saves resolve the PS5 data-sync export.
  - POSIX rename is exported.
  - CPU-time limits are lifted at startup.
  - The built-in upscaler profile applies only to its own game.
  - GTA VI's focus and slow-motion overlay keeps the game's TAA on the frames that need it.

## Tested

Scripted runs on a BC-250, using this package with real saves.

| Game | Result |
|---|---|
| GTA VI | Helix DLSS + frame generation: hand-off 2.6 ms per frame, 0 Helix failures, 30 fps real frames |
| ASTRO BOT | Helix FSR 4 + frame generation: hand-off 0.6 ms, 0 failures |
| Ghost of Yōtei | Helix FSR 4 + frame generation: hand-off 0.9 ms, 0 failures (in a run where memory fit, see below) |
| Marvel's Wolverine | unchanged from 0.1.0 (Helix + frame generation, 0 failures) |

The launcher's own 189 checks pass. Details are in [VALIDATION-0.1.1.md](VALIDATION-0.1.1.md).

## Known limits

- **Helix in Ghost of Yōtei and Demon's Souls on 16 GB.** On the test board (16 GB swap, lz4 zswap, shrinker off as
  MastaG's kernel README asks), the Helix helper ran out of memory at start; the game then has no Helix. 0.1.0 behaves
  the same. In a diagnostic run with the zswap shrinker on, Ghost of Yōtei's Helix worked. If it happens to you, use
  the game's own TAA for these two games.
- **Long play.** Long sessions haven't been tested yet. Neither have Ultra Quality with frame generation in these two
  games.

## Credits

Thanks to Superkeka, MastaG, Lonewolf (HelixSR), nmzik and the original Kyty contributors, Exzap (ZArchive), TeeKay87 and
the HEN cheat authors, the KytyPS5-Modules contributors, and all upstream contributors.
