# KytyPS5 BC-250 Beta 13 — Pure-Vulkan Helix + Zero-Quality-Loss Memory & FrameGen Optimizations

Built directly on Beta 12 (retaining all Neon PM4, fast KYL4/Zstd archive reader, safe-launch, persistent menu settings, unmap batching, and calibrated title profiles) with pure-Vulkan Helix upscaling, zero-quality-loss GPU/RAM reductions, and fixed swap/zswap policy for 16 GB unified BC-250 systems.

## What's new in Beta 13

### Pure-Vulkan Helix upscaler helper (`hlx_server.exe.so`)
- **Unified Pure-Vulkan backend with automatic lazy D3D12 fallback** (zero link-time D3D12/DXGI dependency):
  - **HLX FSR 4**: runs `amd_fidelityfx_upscaler_vk.dll` (extracted automatically from bundled `HelixSR-3.4.1.zip`) on a single `winevulkan.dll` `VkDevice` with direct host RADV `OPAQUE_FD` export (bit-exact `AMDGPU_GEM_METADATA`), async compute queue (`family=1`), pre-warming right after `LayoutReply`, and optional `1x1` dummy masks omitted. Saves **~67 MiB GTT** and cuts standalone FSR 4 GPU time by **~28%** (`3.91 ms` vs `5.42 ms`).
  - **HLX DLSS Model E (`helixsr.dll`)**: runs natively via `NVSDK_NGX_VULKAN_*` when `helixsr.dll` contains Vulkan SPIR-V kernels (`HelixSR_VulkanReady() != 0`), saving **~61 MiB GPU memory** with zero DXVK/vkd3d-proton overhead; automatically falls back to lazy-loaded D3D12 if a user's `helixsr.dll` was built without `--vulkan` or `KYTYPS5_HLX_BACKEND=d3d12` is set.
  - Queue override available via `KYTYPS5_HLX_QUEUE=direct|compute` (defaults to `compute` for FSR 4, `direct` for DLSS Model E).
- Helper sync in `prepare-runtime.py` hashes `hlx_server.exe.so` and automatically extracts `amd_fidelityfx_upscaler_vk.dll` on upgrade.

### Zero-quality-loss Emulator RAM & GPU optimizations
- **Frame Generation guide & HUD-less memory cuts**:
  - `Hudless()` gated on `NativeUpscaler::FgHasHudless()` (**-63.3 MiB** on non-HUD-less titles like Ghost of Yotei).
  - `PreviousHudless()` gated on `Dynamic()` mode (**-31.6 MiB** on 4K fixed 2x Demon's Souls, **-8 to -14 MiB** on fixed 2x GTA VI).
  - Decoupled `kFgHudlessSets = 3` from `kFgSets = 6` in the compatibility upscaler route (**-95.0 MiB** on Demon's Souls).
  - Consolidated Neon core allocates 4 FG guide planes only while `Calibrating()` is active (**-96 MiB GTT** on pre-calibrated GTA VI).
- **Synthetic TAA masks shrunk to `1x1` cleared once** (while preserving GTA VI's full-res same-frame `KYTY_GTA_TAA_MASK=1` history mask): saves **10.5 MiB** + eliminates per-frame full-res compute clears on Demon's Souls and saves **2.6-8 MiB** on GTA VI.
- **Chained `flow_color -> mvc_small` blit** (4x less read bandwidth) and skipped reset-frame MV check passes when `!prev_valid`.
- **Gamescope WSI env scrubbed** in `SpawnHlxServer()` so Wine helpers never load Gamescope WSI.

### Swap & zswap policy fixes for 16 GB BC-250
- Desktop launches and minimal Gamescope session no longer impose `MemorySwapMax=0` by default (opt-in via `KYTYPS5_NO_SWAP=1` / `--disable-session-swap`).
- `--doctor` and launch selector now recommend `zswap.shrinker_enabled=1` and warn when `zswap.shrinker_enabled=N` (which traps cold swapped desktop pages in RAM and triggers OOM kills on 13.5-14.2 GiB GTT titles like Astro Bot, Ghost of Yotei, and Demon's Souls, while providing zero benefit on GTA VI).

---

# KytyPS5 BC-250 Beta 12 — Neon consolidated

A community beta based on Superkeka's KytyPS5-Native, retaining the Neon renderer and selected MastaG BC-250 improvements. The tested game configuration favors stability and frame pacing, not enabling every experimental GPU flag.

## Download and start

Choose ONE of the AppImage, ZIP or TAR.GZ packages; they contain the same runtime. No games, console firmware, keys, saves, generated DLSS network, or personal configuration are distributed.

**Requirements:** AMD BC-250 (Zen 2 x86-64-v3), Linux x86-64 with glibc >= 2.38 for the packaged emulator, access to DRM render nodes and /dev/kfd, a compatible patched AMDGPU/KFD kernel and current compatible Mesa/RADV Vulkan drivers. Tested on CachyOS BC-250 kernel 7.3.7. Other BC-250 installations, SteamOS and 7.4-rc have not been independently gameplay-tested for this beta. The package does not install a kernel or replace the host Vulkan driver. Do not copy someone else's kernel parameters blindly.

```bash
chmod +x KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage
./KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage --doctor
./KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage --prepare-system
# Reboot after changing kernel settings, then rerun --doctor.
./KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage --install-desktop
./KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage
```

For ZIP or TAR, extract with a Linux archive tool preserving executable permissions and symlinks, then substitute `./AppRun` for the AppImage. If FUSE is unavailable, use TAR/ZIP or the AppImage's `--appimage-extract-and-run` option. Keep the bundle together and move it only when not running.

Use the current BC-250 kernel repository instructions: [BC-250 kernel/Mesa packages](https://github.com/MastaG/linux-cachyos-bc250), [emulator packaging and diagnostic switches](https://github.com/MastaG/bc250-emulators). On an already configured CachyOS/Arch BC-250 repository, update with `sudo pacman -Syu` and reboot; do not install Arch packages into SteamOS. Confirm the module capabilities with the doctor. `--prepare-system --dry-run` previews changes; `--prepare-system --status` checks current settings; `--prepare-system --revert` reverses its managed configuration. Administrator approval is required for actual host changes. GPU clock/voltage and CU configuration remain the owner's responsibility.

### Host configuration

Recommended tested parameters: 14 GiB GTT (ttm.pages_limit=3670016) on a 16 GiB BC-250; sched_policy=2, vm_update_mode=0, cwsr_enable=0 where appropriate for the driver; bc250_gfx_queues=2, bc250_cc_write_mode=3, bc250_gfx_eop_events=2, bc250_mtype_rw=1, bc250_fault_prefault=16, bc250_tlb_flush_type=0, bc250_flush_by_runlist=3 **only if exposed by the patched module**. Do not force unsupported options or larger prefault values. The doctor checks capabilities, not the kernel's name. Patch 0035 accelerates GPU page-table cleanup when freeing adjacent ranges; 0033 fixes partial PRT unmap handling on 7.4-rc; 0032 supports batched flush and 0034 exposes prefault. Beta 12 uses the kernel cleanup plus emulator unmap batching but keeps the older safe PRT split and synchronous VA path. It does not claim MastaG's individual performance gains on every game.

The included LOD helper is installed with `--install-helper` (or `--prepare-system`). Optional `--install-helper --disable-zswap-shrinker` disables the system-wide zswap shrinker and records previous state for uninstall. Desktop game launches request a swap-limited systemd user scope when supported; the dedicated Gamescope service has swap disabled by default. To allow swapping in a desktop session, set `KYTYPS5_SWAP=1`. No mandatory real-time scheduling or overclock is imposed.

## What's new

### Native renderer and streaming
- Neon PM4 processing retained, with existing Codex/Superkeka mapping correctness, synchronization, packed restore, register caching, save-data transaction and shader fixes.
- MastaG-derived adjacent unmap coalescing, futex/event-driven guest waits, selective event-flag wakeups, completion caching and GEM-aware placement. GPU mapping waits remain synchronous (VA_DEFER=0).
- Fast parallel/coalesced archive reader for standard Zstd ZArchive and KYL4 (LZ4), direct metadata and scanner support; no full archive extraction. Two bounded workers by default on capable CPUs; a serial Compatibility reader is available under Patches / Advanced. LZ4 is a codec extension: legacy title-specific builds use the consolidated core for LZ4.
- Conservative APR cross-submission lookahead, no aggressive read-ahead, archive cache and copy-once handling. Automatic 12,800 MiB direct memory budget for the calibrated PPSA38500 game on a qualifying BC-250 with 14 GiB GTT.
- Quiet normal gameplay, optional diagnostic tracing. No timed game shutdown; the GPU fault/stall watchdog remains for recovery.

### Audio and controllers
- FFT convolution and two-level reverb, asynchronous reverb/audio processing; restored audio behavior and reduced overhead.
- Cache DualSense controller type; Bluetooth DualSense HD-haptics fallback to regular rumble for the calibrated title, reducing disconnection risk.
- Existing controller-first launcher, keyboard and per-game save handling retained.

### Upscaling and frame generation
- HelixSR 3.4.1 intact official archive, optimized HLX IPC helper and bundled Proton/Wine; offline HLX FSR 4 available on first run. Optional Model E DLSS network must be prepared locally with `--setup-helix-dlss` (the official setup prompts before downloading vendor input); this is a one-time step, not a game-by-game configuration. No generated network is redistributed. If the optional DLSS files are missing the launcher selects FSR 4; if upscaling is unavailable, use game-native rendering.
- On the exact supported PPSA38500 executable hashes/version: default DLSS Performance 1920x1080 to 3840x2160, native motion/depth guides, same-frame history/reactive mask, water despeckle, 1080p working-resolution native FSR3 frame generation, optimized flow and HUD protection. Other versions do not receive those exact-version render patches.
- Preserved prior Beta 11 title-specific routes for ASTRO BOT, Ghost of Yotei, Demon's Souls and Marvel's Wolverine where their exact profiles apply; not all titles have been retested in Beta 12. Unsupported or failed profile detection falls back to native game rendering rather than refusing the launch.
- In-game menu saves upscaler/frame-generation choices per game, shows restart notifications for render-size changes, scrolls the patch list. GoldHEN-style JSON patch support retained; PS Patch System XML support checks title/version and mapped ranges, rejects ambiguous masks/overlapping changes, uses restart-only selection saved in a .enabled sidecar. XML applies only to the matching main module in this implementation. Existing JSON strict original-byte checks are kept.
- Experimental HDR Helix composite, Garlic/non-snooped memory, kernel-aware PRT optimization, batched TLB flush and VA_DEFER=1 are deliberately **disabled**. The all-enabled test black-screened. We do not force a flip-rate override, CPU RT or GPU memory pre-touch. Existing supported presentation/HDR behavior is distinct from the disabled experimental HDR composite.

## First-run and troubleshooting

1. Use --doctor before starting a game. Install the helper if missing, check driver and memory settings, reboot after host changes.
2. Add your own legally obtained game folders or ZAR archives in the launcher. No local developer paths are needed. The launcher supplies all ordinary runtime environment variables.
3. For DLSS use the Setup Helix DLSS shortcut or --setup-helix-dlss once. FSR4 needs no optional network setup. Lossless Scaling is optional and requires your own Steam-owned DLL; do not enable two frame generators together.
4. If a game does not start, use Game TAA/upscaling off and FG off; set the Archive reader to Compatibility. For a clean diagnostic route:
```bash
KYTYPS5_SAFE_LAUNCH=1 ./KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage --runtime --game "/path/to/your/game"
```
For a ZAR archive with a game subdirectory use `/path/to/archive.zar!/game-root`. This route uses the serial consolidated reader without optional title upscaler injection; it is not a guarantee of game compatibility.
5. If testing unmap behavior, `KYTYPS5_UNMAP_BATCH=0` selects individual unmaps. Default is enabled. `KYTYPS5_UNMAP_AB_TRACE=1` enables comparable memory/FG diagnostics for developers; leave it off for normal play.
6. Run --collect-report and attach the game launch log with your title ID/version, distribution, driver/kernel and what happened. Review reports for paths/personal details before sharing. User settings/saves live under XDG_CONFIG_HOME/KytyPS5-Beta and XDG_DATA_HOME/KytyPS5-Beta (or the default ~/.config and ~/.local/share), not inside the read-only AppImage.

## Optional PS5 Gaming Mode (Gamescope)

```bash
./KytyPS5-BC250-2026.12.03-beta12-x86_64.AppImage --install-gaming-mode
```

Uses host Gamescope DRM instead of Labwc. Install Gamescope, Xwayland, PipeWire, PipeWire-Pulse, WirePlumber, systemd (>=256), polkit and D-Bus first. The desktop shortcut enters a standalone session and closes the current login; save desktop work before entering. The launcher provides a return-to-desktop control. This installer has passed a dry-run, not a physical VT handoff test. Steam users can instead add the native Linux AppImage as a non-Steam title without Proton compatibility.

## Evidence and limits

Earlier gameplay on the local CachyOS BC-250 verified active Helix/FG and clean exit with the selected Neon configuration. Unmap batching was preferred in manual play; isolated 8,192-range GPU unmap tests on the patched kernel measured roughly 240 ms without coalescing vs 23 ms with it and preserved neighboring data. The manual gameplay samples had different workloads and are not a controlled FPS benchmark. No universal game compatibility or FPS improvement is promised. The launcher verification suite has 132 passing checks, both reader variants reproduce the real LZ4 executable hash, and the final native emulator ELFs require at most glibc 2.38. The release includes the package manifest and validation results. See the accompanying checksum file.

## Credits and source

Based on [Superkeka/KytyPS5-Native](https://github.com/superkeka/KytyPS5-Native), [MastaG/KytyPS5-Native](https://github.com/MastaG/KytyPS5-Native) (bc250 revision 018752a7b) and their contributors, original Kyty contributors, Neon/Codex integration work, HelixSR, AMD FidelityFX, Exzap/ZArchive, LZ4, Proton/Wine, Mesa, SDL, Avalonia and other libraries. See licenses/THIRD-PARTY.md and retained license notices. Source, exact release branch/tag and checksums are provided for audit; see RELEASE-BUILD.md for reproducibility limitations. Not affiliated with Sony or PlayStation.
