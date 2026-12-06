# KytyPS5 Native BC-250 0.1.1 validation

Date: 2026-12-06.

Host: CachyOS BC-250, kernel 7.3.7-2.475 (MastaG), 16 GB, GTT 14 GiB, `zswap.shrinker_enabled=0` on the kernel command
line.

## Build

- **Backends.** `kyty_emulator_native` and `kyty_emulator_gta_vi` are the same file, sha256 `2696843465b2…`. The
  archive-compatibility variant is `3f1107e5747a…`.
  - Both are built by `beta/packaging/build-release-0.1.1.py`, the 0.1.0 relink recipe.
  - Control: with no source changes, that recipe reproduces the published 0.1.0 executables bit for bit (fast
    `26fe829e…`, serial `90f133fe…`).
  - It recompiles 31 translation units from the release source. The same 31 units built from the pristine 0.1.0 source
    give byte-identical code (`.text`) to the objects 0.1.0 linked. The three exceptions are expected: they are the
    U1/K2 units, linked from their K2 objects.
  - Highest glibc symbol required: 2.38, as in 0.1.0.
- **Helix helper:** sha256 `00f8b2c563e5…`, built from `beta/hlx-helper` in this release.
- **Launcher self-test:** `AppRun --verify` passes 189 of 189 checks, as 0.1.0 does.
- **Routing checks:** `check-package.py` checks the new per-game backends, both switches and the Helix flags.
  - It still fails the same three GTA VI checks that the published 0.1.0 also fails (stale fixtures: no Helix home in the
    sandbox).
- **Environment dry runs.** The selector was dry-run on the five real games, with Helix available.
  - Every setting matches 0.1.0 except: the backend, the two Helix hand-off flags, and the consolidated core's standard
    mapping settings on ASTRO BOT and Ghost of Yōtei.
  - Demon's Souls and Marvel's Wolverine are identical to 0.1.0.

## Gameplay

The runs were scripted, using the package with copies of the user's saves and settings. Cross was pressed through the
debug control socket to get past the menus; the player stands still in game.

| Game | Backend | Settings | Result |
|---|---|---|---|
| GTA VI | consolidated | Helix DLSS E Performance, FSR 3 FG, FIFO 60 | 212 s, Helix 0 failures. Early release on 3000/3000 checked frames and early start on 3000 frames. Hand-off overhead 2.57 ms/frame. 29.9 fps real frames. GTT peak 11.1 GiB. |
| ASTRO BOT | consolidated | Helix FSR 4 Performance, FSR 3 FG | 143 s, Helix 0 failures in play. Early release 3000/3000. Overhead 0.60 ms. Frame generation active, 47 fps shown (p99 23.9 ms). Helix GPU time equal to 0.1.0's (9.5 ms). |
| Ghost of Yōtei | consolidated | Helix FSR 4 Performance, FSR 3 FG | Works when the zswap shrinker is on: 195 s, Helix 0 failures, early release/start 3000/3000, overhead 0.93 ms, FG active, 29.9 fps, GTT peak 13.4 GiB. With the shrinker off, the Helix helper is OOM-killed at start on 0.1.0 and 0.1.1 alike. |
| Marvel's Wolverine | 0.1.0's compatibility backend | Helix FSR 4 Quality, FSR 3 FG | 172 s, Helix 0 failures from 20 s, FG active, the new helper included. Same as 0.1.0. |
| Demon's Souls | 0.1.0's compatibility backend | Helix FSR 4 Performance, FSR 3 FG | Settings identical to 0.1.0. On this host the Helix helper is OOM-killed at start (0.1.0 too). |

The zswap shrinker was switched on only for single diagnostic runs, and switched back off right after.

### Not shipped as a result of testing

- **Wolverine on the consolidated backend.**
  - Its Helix is refused there (motion vectors in format 56, "not a handled format") and it presents at 2 fps.
  - 0.1.0's compatibility backend has Wolverine's working route, so it stays there.
- **Demon's Souls on the consolidated backend.** Helix was not seen working there: the helper was OOM-killed, and two
  boot attempts hit known startup failures. It stays on 0.1.0's backend.
- **Unmap batching on the moved Helix routes.** On the consolidated core, Ghost of Yōtei's Helix start stalled the GPU
  whenever a batched guest unmap ran while the helper started (watchdog, exit 70). 0.1.0's core does the same.
  - Unbatched, the start completes.
  - These routes never had batching in 0.1.0.

## Known limits

- **Helix memory on 16 GB boards.**
  - On this board (16 GB swap, lz4 zswap with the shrinker off), Helix in Ghost of Yōtei and Demon's Souls can fail at
    start: the kernel OOM-kills the helper. Their pool of about 12.6 GiB is resident from boot. 0.1.0 behaves the same.
  - MastaG's kernel README asks for the shrinker to be off (and uses 32 GB swap with zstd). The launcher's warning
    asks for it on. This needs a decision.
- **Startup GPU stall.** Demon's Souls' rare startup GPU stall (exit 70) predates 0.1.0.
- **Untested.** Long play sessions, and the user's own Ultra Quality presets with frame generation in Ghost of Yōtei
  and Demon's Souls. Those exceeded memory on this host.
