# KytyPS5 Native BC-250 0.1.1

A community fork of **[Superkeka's KytyPS5-Native](https://github.com/superkeka/KytyPS5-Native)**, building on the original Kyty emulator, [MastaG's BC-250 work](https://github.com/MastaG/KytyPS5-Native), and [Lonewolf's HelixSR](https://github.com/lonewolf0622/HelixSR). Version 0.1.1 brings together our consolidated native renderer, faster HelixSR hand-off, AMM GTT reclamation and deferred VA sync batching, per-game zswap shrinker control, PS5 CPU thread layout with opt-in RT priorities, automatic kernel capability detection with safe old-kernel fallbacks, ACM spectral/multichannel audio improvements, controller-first launcher, direct archive playback, bundled executable-verified cheats, and portable packaging. The validated target is **CachyOS on AMD BC-250 (GFX1013, x86-64-v3)**.

> [!IMPORTANT]
> This is a community project, not an official Sony or PlayStation product and not a separate reimplementation of Kyty. No games, console firmware, keys, saves, proprietary neural models or commercial Lossless Scaling DLLs are supplied. Use legally obtained game data. Hardware and title compatibility vary; this release is not a guarantee of playability on every board or title.

[**Download 0.1.1**](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/tag/v0.1.1) · [Report an issue](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/issues) · [Upstream](https://github.com/superkeka/KytyPS5-Native)

[![Support me on Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20development-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/davidmorazasanchez)

*Enjoying the project? Voluntary donations help support continued development and hardware testing.*

[Downloads](#downloads) · [What's new](#whats-new-in-011) · [Quick start](#start-here) · [Host preparation](#host-preparation-and-memory) · [Library and archives](#library-and-archives) · [Performance profiles](#performance-profiles) · [Graphics](#graphics-reconstruction-and-frame-generation) · [HelixSR setup](#set-up-optional-helixsr) · [Game sessions](#dedicated-ps5-gaming-mode) · [Tested games](#tested-games-and-compatibility) · [Developer reference](#developer-reference) · [Troubleshooting](#controller-operation-and-troubleshooting) · [Build and validation](#build-source-and-validation) · [Credits](#credits-and-licenses)

## Downloads

| Release asset | Size | Description |
| --- | ---: | --- |
| [AppImage](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage) | 239 MiB | Recommended single-file Linux application. |
| [Portable TAR](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-x86_64.tar.gz) | 293 MiB | Same runtime in an extracted folder, without FUSE. |
| [Source archive](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-source.tar.gz) | 25 MiB | Complete tagged `v0.1.1` source tree (`release/v0.1.1`). |
| [SHA256SUMS](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/SHA256SUMS) | — | Verify the downloads. |
| [Release notes](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/RELEASE-NOTES.md) · [Changelog](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/CHANGELOG.md) · [Validation](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md) | — | Scope of testing, changes, and known limitations. |
| [Build manifest](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/BUILD-MANIFEST.json) · [ELF ABI audit](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/ELF-ABI.json) | — | Exact binary identities and library version requirements. |

The 0.1.1 release is public and is marked as Latest; [0.1.0](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/tag/v0.1.0) and earlier betas remain preserved in [release history](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases). Keep the AppImage or extracted folder at a permanent location, e.g. `~/Applications`. The desktop and dedicated-session installers refer to that location. Re-register shortcuts if it moves.

## What's new in 0.1.1

- **Faster HelixSR hand-off & wider consolidated backend coverage.** Early release and early start overlap GPU work with the optional MIT `hlx_server` helper (`KYTYPS5_HLX_EARLY=0` disables both). ASTRO BOT and Ghost of Yōtei now run HelixSR and native FSR 3.1 frame generation on the consolidated backend (`KYTYPS5_LEGACY_UPSCALER_BACKEND=1` restores 0.1.0 routing).
- **AMM GTT reclamation, deferred VA sync batching & telemetry fix.** Unused 16 MiB automatic (AMM) GTT blocks are reclaimed back to sparse memfd holes under memory pressure, consecutive AMM map records coalesce under fail-closed 2000 ms deferred DRM timeline syncobj waits (`KYTY_AMM_VA_BATCH=1` default, `KYTY_AMM_U1=1` selectable, K2 off), and `KYTY_AMM_STATS` accurately accounts for batched waits.
- **Automatic kernel huge-PDE detection with old-kernel fallback.** On kernels advertising `/sys/module/amdgpu/parameters/bc250_prt_remainder_huge=Y` (patch `0040`/`0039`, e.g. `7.3.7-2.481`), Kyty skips redundant kept-part GEM_VA remaps on split 2 MiB entries; older kernels automatically retain the safe kept-part remap (`KYTY_NATIVE_GPU_KEPT_REMAP=1|0` overrides remain supported).
- **PS5 CPU thread layout with opt-in real-time priorities.** `KYTY_THREAD_LAYOUT=1` partitions guest and host threads cleanly on 16-CPU hosts with an automatic guard on hosts without CPUs 0–15. `KYTY_THREAD_RT=0` (opt-in `=1`) avoids starving kernel softirqs and workqueues without requiring `ksoftirqd` FIFO 99.
- **Per-game zswap shrinker control with opt-in helper.** Persistent per-game **Auto / Enabled / Disabled** setting in the launcher with live status UI and an optional, narrowly scoped lease helper (`--install-zswap-helper` / `--uninstall-zswap-helper`) that restores the exact host value on exit, crash, failed launch, or helper restart without changing boot parameters.
- **Audio, archive & upstream fixes.** Title-made ACM spectral filter decoding with bounded LRU caches and a freed-address reuse fix, multichannel-to-stereo ITU-R BS.775 fold-down (`KYTY_AUDIO_CHANNELS`), pure-Python LZ4 fallback alongside fast `liblz4` in the KYL4 archive scanner, per-title PlayGo (`KYTY_PLAYGO_HACK=1`), ASTRO BOT elapsed-time fix, gamepad remap crash fix, SDL pad stall fix, save-data sync export, POSIX `rename`, and CPU-time limit lift.
- **Expanded Developer settings & bundled verified cheats.** Exposed CPU scheduling, VA batching, AMM demotion/packing, kept-part remap, PlayGo, and live `bc250_prt_remainder_huge` + zswap capabilities in Developer Settings. Bundled executable-verified cheat files start off by default and preserve user toggles across updates.

## Start here

1. Download the AppImage and `SHA256SUMS` from the published 0.1.1 release.
2. In the download directory, make the AppImage executable and start it.

   ```bash
   chmod +x KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage
   ./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage
   ```

3. In the launcher, choose **Add Game Folder**. Pick a directory containing `eboot.bin`, a supported archive, or the parent directory of your library. Then select a game and choose **Play**.
4. Start with **Dmorazasanchez**, **Game default** reconstruction, and frame generation **Off**. This gives you a baseline for that game and host. The launcher can close during play and reopen when the game exits.

Once the AppImage is executable, it can also open from a graphical file manager. Use the same AppImage as a non-Steam game's executable when adding it to Steam and leave forced Proton compatibility off. This is a Linux application. Proton is used separately by the optional HLX helper. A compatible Gamescope session supplies its own display environment. The main launch path runs as your normal user.

### Verify or run without FUSE

If you downloaded both containers and the companion files, run the full checksum list. For a single AppImage download, select its line from the same list.

```bash
sha256sum -c SHA256SUMS
grep -F '  KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage' SHA256SUMS | sha256sum -c -
```

If mounting the AppImage fails, use its extract-and-run mode. The TAR offers an extracted directory you can keep.

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --appimage-extract-and-run

tar -xzf KytyPS5-Native-BC-250-0.1.1-x86_64.tar.gz
./KytyPS5-Native-BC-250-0.1.1-x86_64/AppRun
```

Use the same options shown below with `AppRun` in the extracted directory.

## Host requirements and validation

- **Hardware** is an AMD BC-250 with an x86-64-v3 CPU. Available cores, compute units, VRAM and GTT vary by board and host configuration.
- **Driver stack** is a BC-250-capable AMDGPU/KFD kernel, Mesa RADV, the Vulkan loader, and read/write access to the matching `/dev/dri/renderD*` and `/dev/kfd`. The host supplies GPU queues, memory mappings and synchronization. Newer kernels exposing `amdgpu.bc250_prt_remainder_huge=Y` (`7.3.7-2.481+` / patch `0040`/`0039`) are detected automatically; older kernels remain supported via automatic kept-part remap fallback.
- **Userspace** for the complete package imports glibc **2.44**, GLIBCXX **3.4.35**, and CXXABI **1.3.13**. The consolidated fast and serial cores (and `kyty-zswap-helper` / `kyty-zswap-lease`) themselves import at most glibc **2.38**. Compatibility graphics and reference routes contribute to the higher package floor. The bundle includes .NET and Python.
- **Desktop and input** use the host display, audio and input services. Use X11 or an Xwayland-enabled session for the launcher. DualSense discovery depends on the system exposing the controller to SDL.

Validation used CachyOS BC-250 kernel `7.3.7-2.481-cachyos-bc250` (`bc250-fixes 1-5`), glibc 2.44 and Mesa RADV for GFX1013. The tested board has 40 active compute units, 512 MiB VRAM, 14 GiB GTT, 16 GB swapfile, `zswap.enabled=Y`, and `zswap.shrinker_enabled=N`. The validation report covers package/ABI audits, clean-XDG portability for both AppImage and TAR, launcher self-tests (`201/201`), ACM audio tests (`7/7` async & sync), zswap helper concurrency/recovery tests (`48/48`), and live multi-game regressions run directly from the built `0.1.1` AppImage. [Validation report](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md)

## Host preparation and memory

The BC-250 is a shared-memory CPU/GPU system. The board normally has 16 GB of physical RAM; the amount available to Linux and the GPU depends on firmware reservations and the driver. Larger games can require most of that pool. Do not equate GTT addressable capacity with extra physical RAM.

| Item | Recommendation / explanation |
| --- | --- |
| BIOS UMA / VRAM | 512 MiB is the validated configuration. On compatible P3.00 Chipset Menu BIOS, see Chipset → GFX Configuration → UMA Frame Buffer Size. For stock firmware, consult [bc250_memcfg](https://github.com/fanoush/bc250_memcfg) before changing settings. No BIOS flashing is required by this package. |
| BC-250 patched kernel | [MastaG's linux-cachyos-bc250](https://github.com/MastaG/linux-cachyos-bc250) is a relevant source of the required driver patches. Choose a kernel matched to the installed system and retain a working boot entry. |
| GTT | `ttm.pages_limit=3670016` corresponds to 14 GiB with 4 KiB host pages. Insufficient addressable memory can prevent large titles from loading. |
| Compute units | The validation board has 40 active CUs. Other boards can differ; a setting cannot unlock physically unavailable units. |
| GPU clock governor | [cyan-skillfish-governor](https://github.com/filippor/cyan-skillfish-governor) can manage the board's GPU clocks. Use frequencies, voltages and cooling suitable for your own board; no overclock is applied automatically. |
| Swap and zswap | Keep a sensible host memory policy. Dedicated Gaming Mode permits swap by default. On 16 GB boards, Ghost of Yōtei and Demon's Souls with HelixSR and frame generation benefit from enabling the zswap shrinker during play, while heavy streaming titles prefer it off. Version 0.1.1 adds per-game **Auto / Enabled / Disabled** zswap shrinker control backed by an optional, opt-in lease helper (`--install-zswap-helper` / `--uninstall-zswap-helper`) that restores the exact host value on exit, crash, or restart without changing boot parameters. |
| Compositor | A lightweight dedicated session leaves more memory than a full desktop with background applications. Actual savings vary; no guaranteed idle-RAM or FPS figure is claimed. |

### Configure a supported host

First inspect your machine from a terminal in Desktop Mode:

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --doctor
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --prepare-system --status
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --prepare-system --dry-run
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --install-zswap-helper --dry-run
```

If the driver is appropriate and required settings are missing, review the proposed changes, then run `--prepare-system` with administrator access and reboot. The tool detects known Limine, GRUB, SteamOS and rpm-ostree configuration styles, records its changes, and installs the `kyty-lodhw` helper. Installer detection is not a claim that the 0.1.1 binaries have been validated on every distribution. It does not install a new kernel, flash firmware or set an overclock.

To enable automatic per-game zswap shrinker switching without changing boot parameters or granting broad passwordless root, optionally install the narrowly scoped lease helper:

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --install-zswap-helper
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --uninstall-zswap-helper
```

| Managed setting | Purpose |
| --- | --- |
| `ttm.pages_limit=3670016` | Target 14 GiB GTT on the validated configuration. |
| `amdgpu.sched_policy=2`, `amdgpu.vm_update_mode=0` | GPU queue and virtual-memory update policy for this native backend. |
| `amdgpu.cwsr_enable=0` | Stock-module setup; patched modules have their own wave-save handling. |
| `amdgpu.bc250_cc_write_mode=3`, `amdgpu.bc250_gfx_eop_events=2` | Patched-driver CU selection and end-of-pipe event path. An enabled parameter does not prove event delivery succeeds. |
| `amdgpu.bc250_gfx_queues=2`, `amdgpu.bc250_mtype_rw=1`, `amdgpu.bc250_tlb_flush_type=0`, `amdgpu.bc250_flush_by_runlist=3`, `amdgpu.bc250_fault_prefault=16` | Additional patched-driver settings, offered only when the running module exposes them. |
| `kyty-lodhw.service` | Optional privileged GPU-register helper, installed separately from ordinary game processes. |
| `kyty-zswap-helper.service` | Optional opt-in per-game zswap shrinker lease service (`--install-zswap-helper` / `--uninstall-zswap-helper`). |

Existing conflicting values are reported for review; do not blindly copy module arguments from another kernel. After reboot, inspect `--prepare-system --status` and `--doctor` again. `--prepare-system --revert` reverses managed changes; reboot afterwards. For manual upstream driver information see [BC-250 AMDGPU notes](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/blob/v0.1.1/tools/bc250-amdgpu/README.md).

**Other distributions:** older betas were tested on SteamOS, but the complete 0.1.1 package has newer library requirements. The AppImage is not a statically linked universal Linux binary. SteamOS, Bazzite, Fedora and other Arch variants must satisfy the ABI and host-driver requirements; they are not claimed as validated 0.1.1 targets.

## Library and archives

**ZAR, Fast ZAR and LZ4 are integrated into the consolidated release.** Fast and serial describe the read path; Zstandard and KYL4/LZ4 describe the archive codec. Changing the extension or switching the reader does not convert an archive. There is no guarantee that LZ4 makes every game faster: storage bandwidth, compression ratio, CPU cost, cache behavior and the title's streaming pattern all matter.

| Input | Parallel reader | Compatibility reader |
|---|---|---|
| Extracted game directory with `eboot.bin` | Yes | Yes |
| Standard ZArchive with Zstandard blocks, `.zar` | Yes | Yes |
| KYL4 ZArchive with LZ4 blocks, `.zar`, `.lz4.zar`, or `.lz4` | Yes | Yes |

The two readers are available with the consolidated backend. **Parallel (Zstd / KYL4)** is the default and coalesces reads of compressed blocks. **Compatibility (serial)** reads the same formats through a simpler I/O path. Use the serial reader if you are investigating archive errors or streaming problems. The **Compatibility performance profile** and the **Compatibility archive reader** are separate settings.

The launcher reads title, version and artwork directly from a supported archive, including a game inside a nested directory. It caches the selected metadata and hands the original archive plus its nested path to the core. Archives can remain on an external drive. If a drive's mount path changes, add the library again under its new path. A standalone LZ4 stream needs conversion to a KYL4 ZArchive. Choose the consolidated backend for KYL4. The reference executables accept extracted games and their supported standard ZArchive inputs.

### Create an archive

Use legally obtained, supported game data. Exzap ZArchive writes a standard archive from an extracted directory. Packwright 1.4.3 can stream supported PS5 debug packages into standard ZArchive without first creating a complete extracted game directory. Check the generated archive before relying on it.

```bash
zarchive /path/to/extracted-game /path/to/game.zar
packwright convert /path/to/supported-debug.pkg --to zar -o /path/to/game.zar
packwright verify /path/to/game.zar
```

A KYL4 archive needs a writer that explicitly emits the KYL4 format. The file extension alone does not change the codec. A standalone KYL4 converter remains outside the verified distribution. [Exzap ZArchive](https://github.com/Exzap/ZArchive) · [Packwright 1.4.3](https://github.com/itsmemac/Packwright/releases/tag/v1.4.3)

### Updates, DLC and patches

There is no verified one-click PKG update installation or separate update-archive overlay in 0.1.1. Use a supported, legally obtained game directory or archive with applicable update contents already merged; delta updates can require a dedicated tool. Back up the base game and saves first. Add the resulting game to the library again if its path changes. DLC recognition and version-checked patches depend on the title and backend; a different executable hash can disable previously applicable patches or reconstruction profiles.

Use a game's settings to inspect the available patches and cheats or import a compatible JSON/XML patch. Only use version-matched patches; an option appearing in the launcher does not prove that the patch is compatible with every build. Keep game modifications independent of performance experiments.

## Performance profiles

Open **Settings → Performance Profiles** for the global selection. To try a change on one game, open that game's settings. Use **Inspect configuration** for one profile or **Compare profiles** for the settings that differ.

| Profile | What it changes |
|---|---|
| **Dmorazasanchez** | Recommended starting point. Uses the consolidated 0.1.1 defaults: block-aware AMM allocation, AMM GTT reclamation, deferred VA sync batching (`KYTY_AMM_VA_BATCH=1`), PS5 CPU thread layout with opt-in RT off (`KYTY_THREAD_LAYOUT=1`, `KYTY_THREAD_RT=0`), and automatic kernel `bc250_prt_remainder_huge` detection. |
| **MastaG** | Uses the smallest suitable contiguous AMM range and requests renderer unbind batching, presentation drain isolation, stream renewal after mapping changes, explicit synchronization and deferred VA completion. The core probes the driver before activating optional paths. Settings supported only by the MastaG reference engine are shown in Developer Settings. |
| **Superkeka Main** | Uses first-fit AMM allocation. Choose **Main** on the Superkeka card and apply it. |
| **Superkeka Dev** | Uses block-aware best-fit AMM allocation. Choose **Dev** on the same card and apply it. |
| **Compatibility** | Uses conservative memory mapping and batching settings, disables GEM_VA2 and deferred VA completion requests, and uses APR lookahead mode 0. |
| **Custom** | Starts with the consolidated defaults and applies your individual strategy choices. |

Both Superkeka variants request a transient per-game no-swap scope where the user session permits it. The system swap configuration stays in place. If the scope is unavailable, the host session policy applies.

A per-game profile can inherit the global configuration. **Restore profile defaults** returns the selected scope to its base strategy values. **Inherit global performance settings** clears the game-specific profile and strategy overrides. The active profile and manual overrides are visible in the launcher. If a driver feature falls back, the selected profile stays saved. Check Developer Settings and the launch log for the effective result.

### How the native backend works

The fork is designed around the BC-250's AMD GPU architecture. Guest PS5 command buffers are translated and submitted through the native GPU path, using AMDGPU/KFD queues, GEM-backed memory mappings and GPU synchronization. Rendering work and asynchronous compute can use separate hardware queues; guest memory ownership, submission ordering and fence completion still have to be preserved. Native ray tracing, resource mappings and PS5 register handling remain title- and driver-dependent.

The consolidated build integrates selected Superkeka, MastaG and local development changes, not a wholesale replacement with either upstream binary. Major areas include:

- **AMM memory allocation and unbind batching:** reduce redundant work across adjacent mappings; allocation strategy can be changed independently.
- **APR streaming:** retain archive readers/cache, coalesce reads and avoid redundant copies where supported; lookahead and read advice are selectable.
- **GPU submission and synchronization:** explicit VA synchronization, PRT mapping handling, VM-generation tracking, optional GEM_VA2 probing and hardware queue selection. Advanced paths are gated by actual kernel support, and a requested feature can fall back.
- **Audio and controllers:** selected asynchronous ACM, two-level convolution and DualSense changes from MastaG, with title-specific compatibility behavior.
- **Temporal graphics:** version-checked reconstruction, same-frame depth/motion/history inputs, Vulkan-first HelixSR helper and FSR 3.1 integration. These paths preserve the game's own graphics when the replacement interface cannot be verified.

The **Dmorazasanchez profile is a strategy preset**, not an assertion that every integrated feature is faster than every upstream alternative. Profile comparison and separate reference executables are provided so users can measure differences on their own board.

### Developer options and reference engines

- **Kernel capabilities** shows evidence for GEM_VA2, deferred TLB batching, huge PDE remainder (`bc250_prt_remainder_huge` patch `0040`/`0039`), explicit synchronization, EOP, and live zswap shrinker/helper status.
- **CPU and scheduling** exposes **PS5 CPU thread layout** (`KYTY_THREAD_LAYOUT`: PS5 layout / Host split / Off) and **Guest real-time thread priorities** (`KYTY_THREAD_RT`: Off recommended / Opt-in FIFO/RR).
- **AMM and GPU memory management** expose **Zswap shrinker** (`Auto`/`Enabled`/`Disabled`), **AMM GTT unused block demotion** (`KYTY_AMM_DEMOTE`), **AMM resident packing** (`KYTY_AMM_RESIDENT_PACK`), **Split 2 MiB kept-part remap** (`KYTY_NATIVE_GPU_KEPT_REMAP`: Auto / Force On / Force Off), **AMM deferred VA sync batching** (`KYTY_AMM_VA_BATCH`), and **AMM U1 map batching** (`KYTY_AMM_U1`). **APR** controls archive streaming with lookahead modes 0–3 and normal, random, or sequential read advice.
- **Archive processing** exposes **Parallel (Zstd / KYL4)** vs **Compatibility (serial)** readers and per-title **PlayGo** (`playgo` / `KYTY_PLAYGO_HACK`).
- **Reference executables** are separate MastaG and Superkeka Dev routes for technical comparison. Their saves are isolated from the default consolidated route. Superkeka Main is available as an integrated profile. Legacy and reference engines can expose a narrower graphics and archive feature set.
- **Experimental options** include selected GPU-memory and PRT strategies. Keep the profile defaults unless testing a specific feature and reviewing the startup evidence.
- **Ray tracing** is a separate option on supported routes. Patches and cheats are checked against the selected game's identity and version. Keep corrections, patches and performance tests independent so you can identify the source of a change.

## Graphics, reconstruction and frame generation

Three settings describe different parts of the graphics pipeline.

1. **Render resolution** controls the internal rendered image where the title allows it. With an HLX ratio preset, internal rendering is relative to the selected reconstruction output.
2. **Reconstruction output** is the image size produced by the selected upscaler. **Use screen resolution** follows the screen setting. A supported preset can reconstruct at an intermediate size such as 1440p or 1800p before output scaling.
3. **Display resolution and refresh rate** describe the presentation target. The compositor and display decide which output modes, HDR and VRR capabilities are available.

For a new title, start with **Game default** reconstruction. This lets the title use its native TAA or reconstruction path. After setup, **Automatic** can select HLX FSR 4 for a compatible title. **HLX / FSR 4** and **HLX / DLSS (Model E)** request specific methods. The launcher keeps the saved selection and reports the effective game-native fallback when a requested component is unavailable. Some resolution and reconstruction changes apply on the next launch.

### HelixSR Vulkan-first architecture (Neon integration)

The release retains the Vulkan-capable HLX IPC helper and the optimized native reconstruction route. The optional helper runs with Proton Wine 11, while Kyty itself remains a native Linux executable. With compatible locally imported HelixSR files, the helper prefers Vulkan, using the Vulkan FSR runtime or the Vulkan-ready DLSS Model E network. A legacy D3D12 route is available where the helper's capability checks require it; otherwise the title can retain its native reconstruction. Do not assume a selected method is active: inspect the startup and helper logs.

Live 0.1.1 testing confirmed native Vulkan HelixSR FSR 4 and DLSS Model E reconstruction with early release/early start hand-off running on AMD BC-250 / RADV GFX1013 with render-resolution motion vectors, depth, temporal jitter, reactive masks, and supplied history-control masks across verified profiles.

### Choosing a render preset

| Preset | How to use it |
| --- | --- |
| Game default / Dynamic | Establish native behavior first; the title controls its render scale when supported. |
| DLAA / Ultra Quality | Higher internal resolution; may leave insufficient memory or GPU time for frame generation. |
| Quality | Typically 2560×1440 internal for 4K on a compatible title profile. |
| Balanced | Typically 2304×1296 internal for 4K on compatible profiles. |
| Performance | Typically 1920×1080 internal for 4K on compatible profiles; a sensible starting point for demanding titles. |
| Ultra Performance | Lower internal resolution where supported; expect more reconstruction artifacts. |

These are profile-dependent choices, not a universal PS5 render-resolution table. A 4K display, a 4K reconstruction output and native 4K rendering are three different things. Frame generation does not increase the underlying simulation rate. The game's render mode, compositor and TV refresh range all affect what is presented.

### Native FSR 3.1 frame generation

The frame-generation route is designed to interpolate using depth and motion from the game rather than just doubling identical images. On a matching, version-checked profile, the release uses resolution-aware working buffers (1080p Performance, 1296p Balanced, 1440p Quality), early temporal guides, a 32-phase camera-jitter option, same-frame history-control input and HUD-less pairing where required. It retains a separate native rendering path and does not promise that every frame will have usable guides.

On a supported profile with a verified executable, the correction menu provides these individual controls (enabled by default in that tuning group):

| Control | Intended effect |
| --- | --- |
| Correction master | Toggles all four corrections together, retaining individual choices; does not switch off FSR 3.1 itself. |
| Screen-edge correction | Reduce artifacts near the boundary of generated frames. |
| Local shadow and vehicle correction | Reduce ghosting around moving shadows and vehicles. |
| Local strength | 0.0–1.0 in 0.1 steps, default 0.5. |
| Character and occluder correction | Reduce artifacts at foreground silhouettes. |
| Temporal shadow stabilization | Reduce flicker between generated frames. |

These are intended corrections, not a guarantee of artifact-free interpolation in every scene. Live 0.1.1 AppImage regressions verified active 2× FSR 3.1 frame generation with zero GPU faults or OOMs on Ghost of Yōtei, Demon's Souls, and ASTRO BOT on kernel `7.3.7-2.481`; multi-hour endurance sessions remain outside formal benchmarks.

In **Upscaling & Frame Generation**, use **Frame Generation → FSR 3 · 2×** on a supported title. The core uses the game's depth and motion to insert a generated frame between rendered frames. **Automatic** can enable it below 50 rendered FPS where supported, and the core can pause it under memory pressure. A 30 FPS render rate with 2× frame generation can present around 60 FPS while the game logic and input still follow its rendered frames.

Some version-checked titles expose extra **Frame Generation Corrections**. The master switch controls four corrections together and keeps their individual choices. Depending on the verified title, you may see screen-edge correction, local shadow or vehicle correction, character and occluder correction, and temporal shadow stabilization. Local strength adjusts the local correction. Resolution-aware working buffers and 32-phase jitter, depth, motion and history corrections are used on the matching integration paths. These controls can differ by title and build.

### Lossless Scaling frame generation

**Fixed 2×** doubles presentation frames. **Adaptive 60 FPS** aims for a 60 FPS presentation target. The two Lossless Scaling modes use the MAKO presentation layer and need a compatible `Lossless.dll` from your own Lossless Scaling installation. Kyty can detect it in a Steam library or import it explicitly:

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --setup-lossless "/path/to/Lossless.dll"
```

Choose one frame generator for troubleshooting. Active Lossless Scaling takes precedence over native FSR 3.1. If its DLL is unavailable, the launcher reports that the requested frame generation is off. Try the game with frame generation **Off** first if you see ghosting, uneven pacing, black screens or memory pressure.

## Set up optional HelixSR

You can play with game-native graphics before setting up anything here.

### HLX FSR 4

1. Obtain the official **HelixSR 3.4.1 ZIP** and a compatible **Proton Wine 11** runtime. Use the Proton `files` directory that contains executable `bin/wine`. [HelixSR 3.4.1 ZIP](https://github.com/lonewolf0622/HelixSR/releases/download/v3.4.1/HelixSR-3.4.1.zip) · [CachyOS Proton](https://github.com/CachyOS/proton-cachyos)
2. Register Proton and import the ZIP. Keep the Proton directory in place because Kyty registers it by path.

   ```bash
   ./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --import-upscalers \
     --proton "/path/to/Proton/files" \
     --helix-zip "/path/to/HelixSR-3.4.1.zip"
   ```

3. The importer checks Proton Wine's major version and verifies the ZIP hash. It copies the selected Vulkan and DX12 FSR files and notices into your Kyty data directory. Check `--doctor`, choose **HLX / FSR 4** or **Automatic** for a compatible game, then check its launch log for the effective graphics path.

The official ZIP SHA-256 is `31ab3fcee0aa385712c123c6717dc579c60aeaeff40f705dbe91753f96ac46da`. Pass the original release ZIP to the importer. If Proton moves, register its new `files` path. A successful import confirms local file availability. A game launch provides the evidence that the route initialized.

### HLX DLSS Model E

Register Proton and have the same official HelixSR ZIP available. Run this explicit setup from a terminal:

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage \
  --setup-helix-dlss "/path/to/HelixSR-3.4.1.zip"
```

HelixSR can prompt before obtaining NVIDIA components. Its setup generates the network locally and places the result under the Kyty user data directory. The optional desktop shortcut also opens setup in a terminal and asks for the ZIP path. When setup succeeds, choose **HLX / DLSS (Model E)** for the applicable title and restart the game. A game launch does not initiate a network download or substitute FSR 4 for missing DLSS. See the startup log for the recorded fallback if initialization fails.

## Dedicated PS5 Gaming Mode

The **0.1.1** optional session uses the host's **Gamescope DRM backend**, Xwayland, a private session bus and PipeWire audio instead of the previous standalone Labwc-based Minimal Mode installer. It is separate from Steam Game Mode and from the developer's personal Limine boot entries. The supported installation is through the release itself; no personal paths or existing developer boot configuration are required.

Save all desktop work first: entering the dedicated session closes desktop applications and switches the system session. A compatible host needs Gamescope with DRM, `--expose-wayland`, `--xwayland-count` and `--adaptive-sync` support, Xwayland, D-Bus, PipeWire, pipewire-pulse, WirePlumber, polkit and systemd 256 or later with a supported PAM login policy. The installer performs host preflight checks. If these are missing, use ordinary desktop or Steam Game Mode instead.

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --install-gaming-mode --dry-run
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --install-gaming-mode
```

The installer requires administrator access for system integration. Keep the release in its permanent location. Open the installed PS5 Minimal/Gaming Mode menu entry. During a normal game launch, the controller-first GUI can exit to free resources, a supervisor keeps the session alive, and the launcher reopens when the game exits. Closing the entire launcher or requesting Return to Desktop Mode leaves the session; the health mechanism attempts to restore the desktop on failure. Standalone Gamescope is not a full desktop window manager, and desktop-style Alt+Tab is not guaranteed.

The dedicated session allows swap by default. `--disable-session-swap` is an explicit experimental opt-in; it can increase out-of-memory risk on this 16 GB board. Do not use it as a universal speed setting.

**Recovery:** use Ctrl+Alt+F4 to reach a text console if the installed session cannot return to the desktop, then log in and run `sudo /var/lib/kyty-beta-system/session/ps5-minimal-control desktop`. Use the host's ordinary recovery tools if a kernel/GPU hang prevents switching consoles. After returning to the desktop, `--uninstall-system` removes the managed session/helper and restores backed-up system definitions. It does not remove saves. Re-run `--prepare-system` if you want to reinstall only the helper and managed host presets.

## Tested games and compatibility

The following covers and gameplay observations summarize tested titles on BC-250. Live `0.1.1` AppImage regressions on `7.3.7-2.481` verified Ghost of Yōtei, Demon's Souls, and ASTRO BOT with Helix FSR 4 + FSR 3.1 FG and per-game zswap shrinker management (0 GPU faults, 0 OOMs); Marvel's Wolverine keeps its verified `0.1.0` compatibility route. See [VALIDATION-0.1.1.md](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md) for measured runs and limits.

| Game | Historical gameplay observations |
| --- | --- |
| <a href="https://www.playstation.com/en-us/games/astro-bot/"><img src="https://image.api.playstation.com/vulcan/ap/rnd/202406/0500/8f15268257b878597757fcc5f2c9545840867bc71fc863b1.png?w=400" width="96" height="96" alt="ASTRO BOT cover"></a><br>**ASTRO BOT** | 60 FPS. Helix improved image quality in my test. |
| <a href="https://www.playstation.com/en-us/games/demons-souls/"><img src="https://image.api.playstation.com/vulcan/img/rnd/202011/1717/GemRaOZaCMhGxQ9dRhnQQyT5.png?w=400" width="96" height="96" alt="Demon’s Souls cover"></a><br>**Demon’s Souls** | Performance ran at 60 FPS. Cinematic ran at 30 FPS, or 60 FPS with frame generation. Helix improved image quality in my test. |
| <a href="https://www.playstation.com/en-us/games/ghost-of-yotei/"><img src="https://image.api.playstation.com/vulcan/ap/rnd/202607/2723/890df32c227f619c5bd80e9f34ba2be53d0fea4b1615adee.png?w=400" width="96" height="96" alt="Ghost of Yōtei cover"></a><br>**Ghost of Yōtei** | Performance ran at 60 FPS. Quality and Ray Tracing each ran at 30 FPS, or 60 FPS with frame generation. |
| <a href="https://www.playstation.com/en-us/games/marvels-wolverine/"><img src="https://image.api.playstation.com/vulcan/ap/rnd/202605/2215/a69481c5fa50fe19f42896d84fb7cbf37ab8646801a93322.png?w=400" width="96" height="96" alt="Marvel’s Wolverine cover"></a><br>**Marvel’s Wolverine** | Performance ran at 60 FPS. Fidelity ran at 30 FPS, or 60 FPS with frame generation. I played past the spot that previously crashed. |

### Title profiles shipped in 0.1.1

The following are starting choices from the release's actual title-default JSON files, not fixed requirements. Global settings, per-game choices, executable/version checks and runtime component availability determine the effective route. In particular, optional HLX and FG may fall back.

| Game | Title ID / historical tested version | Starting title profile and notes |
| --- | --- | --- |
| **Ghost of Yōtei** | PPSA26344 / 02.002.000 | HLX FSR 4, Quality, 4K, FSR 3.1; earlier work addressed additional-content loading, video frame size and reserved VMID behavior. |
| **Demon's Souls** | PPSA01341 / 01.007.000 | Scream assertion recovery requested; earlier versions included recovery/audio and version-specific HDR-pass experiments. |
| **ASTRO BOT** | PPSA21567 / 01.018.000 (EU) | HLX FSR 4, Performance, FSR 3.1; exact executable matching for manual reconstruction presets. |
| **Marvel's Wolverine** | PPSA03671 / 01.001.005 | HLX FSR 4, Balanced, 4K, FSR 3.1; previous development work targeted clock timing, shader handling and the opening-area crash. |

For other title versions, do not assume these choices or patches work; start game-native with frame generation off. Historical observations such as 30 rendered / 60 displayed FPS do not mean this release maintains that rate in every scene.

### Recommended starting test for demanding titles

Start with Dmorazasanchez, the consolidated Parallel archive reader, 1080p Performance reconstruction to 4K, and frame generation **Off**. After confirming the game and Vulkan reconstruction are stable, try native FSR 3.1 2× and the default corrections. Use FIFO as an initial presentation mode, where appropriate. Balanced and Quality require more resources; compare with FG disabled before increasing render resolution. Verify effective native RT, archive-reader, mapping and reconstruction selections from the log rather than assuming an option saved in the UI is active.

If textures load late or disappear, compare the serial archive reader, APR settings and native rendering before changing multiple things. LZ4 is not a universal cure. Current GEM_VA2 kernel research is not part of this release.

## Controller, operation and troubleshooting

- Use the DualSense PS button to open the in-game controls where supported. In the launcher, use the D-pad and confirm/back buttons. On a keyboard, use arrows, Enter and Escape. `F3` opens settings, `F4` opens the library, `F10` opens session controls, and `F11` toggles fullscreen.
- **The launcher fails to start.** Run it from a terminal so you can see the error. Try the TAR's `AppRun` if FUSE mounting fails.
- **The library skips an archive.** Check that the input exists, the mount path is stable, the archive is complete, and its content matches the codec. Try adding it directly. For playback failures, try **Compatibility (serial)** on the consolidated backend.
- **The game fails to initialize graphics.** Run the doctor. Check RADV selection, render-node access and KFD access. Try the **Compatibility** profile or start the launcher with the Safe Launch environment setting below to see whether optional paths are involved. A host without the required AMDGPU/KFD features needs a suitable host configuration.
- **A setting did not take effect.** Check the game-specific profile, the selected executable and its log. Reopen the game after changing startup-only graphics settings. The title, version and capability checks can determine which controls apply.

### Desktop shortcut and Safe Launch

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --install-desktop
KYTYPS5_SAFE_LAUNCH=1 ./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage
```

The desktop shortcut points to the current AppImage location. Run the installer again if you move it. Safe Launch selects the consolidated serial archive reader and disables optional graphics injection for launches in that session. Start the launcher again normally to return to your saved choices.

### Diagnostic commands and optional host preparation

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --doctor
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --doctor --json
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --collect-report
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --install-zswap-helper --dry-run
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --prepare-system --status
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --prepare-system --dry-run
```

The doctor reads CPU and GPU information, render and KFD access, kernel capabilities, memory and swap, and available session information. `--collect-report` saves a local diagnostic archive. Review it before sharing because logs can contain system details and paths. `--prepare-system --status` and `--prepare-system --dry-run` show the optional managed host presets. Applying those presets requires administrator access and a reboot. `--prepare-system --revert` reverses the managed preset changes. Skip these preparation commands on a correctly configured host.

### Troubleshooting checklist

| Symptom | Start with |
| --- | --- |
| AppImage does not open | Executable permission, host ABI/driver, terminal error, extract-and-run or TAR. The full package requires glibc 2.44 / GLIBCXX 3.4.35. |
| Game opens to a black screen or stops loading | `--doctor`, correct AMDGPU/KFD access, GTT capacity, helper status and supported kernel settings. Try Safe Launch; do not assume a particular black screen has one cause. |
| Texture/asset streaming stalls | Try serial vs parallel archive reader with the same archive; verify archive integrity, storage health and available memory. Compare APR lookahead/read advice individually. |
| HLX falls back to game graphics | Verify the title hash, imported HelixSR 3.4.1 files, executable Proton Wine 11, and for DLSS the locally generated network. Check the effective route in logs. |
| FG produces ghosting, flicker or low real FPS | Test FG off first; use a lower render preset, reduce other memory use and compare correction toggles individually. Keep only one frame generator active. |
| Controller not recognized | Verify host input permissions and SDL discovery; use a normal user session with working audio/input services. |
| Save not found | Check the selected backend, XDG data directory, title ID and game user ID. Reference engines have separate writable state. Restore from backup only when the game is closed. |
| EOP or VA2 capability unavailable | Read the core's startup probe. Keep the working mapping path instead of forcing unsupported ioctls or driver flags. |

For a useful bug report, include release/version, kernel and Mesa, BC-250 configuration, title ID/version, selected backend, archive reader, render/output size, upscaler and FG state, steps to reproduce and the relevant log excerpt. `--collect-report` creates a local report; inspect/redact private data before sharing. Never upload game files, console keys, firmware or personal saves.

## Saves, updates and offline use

| Location with default XDG paths | Contents |
|---|---|
| `~/.config/KytyPS5-Beta` | Library settings, profiles, and per-game selections |
| `~/.local/share/KytyPS5-Beta/runtime/_SaveData` | Consolidated game saves |
| `~/.local/share/KytyPS5-Beta/reference-runtime` | Per-reference writable game data |
| `~/.local/share/KytyPS5-Beta` | Patches, auxiliary data and optional graphics imports |
| `~/.cache/KytyPS5-Beta` | Archive metadata and artwork cache |
| `~/.local/state/KytyPS5-Beta` | Launch logs and diagnostic state |

The active XDG variables override these defaults. To update, quit the launcher and replace the AppImage or extracted directory. Keep the XDG directories to retain your choices and saves. The launcher, library and core work offline with local game data and an already configured host. Optional setup is separate.

### Backup and removal

Before upgrading, copy the consolidated `_SaveData` directory, any reference-runtime saves you use, and configuration profiles while games and the launcher are closed. Preserve the same XDG paths and game user identity. Keep an older verified AppImage for rollback. To remove desktop shortcuts use `--install-desktop --remove`; to remove managed system integration use `--uninstall-system` and `--prepare-system --revert` as applicable. Return to desktop before uninstalling a dedicated session. Do not delete the data directories unless you explicitly want to delete saves and settings.

## Developer reference

These controls are for testing and troubleshooting, not a list of mandatory environment variables. The runtime selector owns many effective values; a variable set manually can be ignored or replaced by the selected profile. Use **Developer Settings**, **Inspect configuration** and the startup log. An option supported by a reference executable is not necessarily implemented by the consolidated core.

The release records **129 launcher setting IDs**. In addition to library/profile settings, the UI covers screen resolution, HDR policy, fullscreen, FIFO/Mailbox/Immediate presentation, 30/60/120 virtual vblank, GPU choice, overlay, supported native GPU residency/mapping and queue controls, CPU thread layout (`KYTY_THREAD_LAYOUT`) and opt-in real-time priorities (`KYTY_THREAD_RT`), AMM deferred VA sync batching (`KYTY_AMM_VA_BATCH`, `KYTY_AMM_U1`), AMM GTT demotion/resident packing (`KYTY_AMM_DEMOTE`, `KYTY_AMM_RESIDENT_PACK`), split 2 MiB kept-part remap (`KYTY_NATIVE_GPU_KEPT_REMAP`), per-game zswap shrinker (`Auto`/`Enabled`/`Disabled`), per-title PlayGo (`playgo`), reconstruction, frame generation, CPU affinity/nice, console language and user, keyboard/controller mapping, volume, vibration, microphone, patches and DLC paths. Unsupported options may be hidden or ignored for a selected title/backend.

<details>
<summary><strong>Advanced runtime strategy registry — all 42 entries</strong></summary>

The following table is generated from the `runtime-settings.json` registry (shipped with `0.1.1`). Baseline means the registry baseline, not a promise that every title starts with that value. A dash means no common baseline or no supported route declared. MastaG and Superkeka reference options remain scoped to supported engines. Experimental and measurement-only controls can regress stability.

### APR and AMM asset streaming

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_AMM_POOL_POLICY` | `dmoraza` | `dmoraza`, `mastag`, `superkeka-main`, `superkeka-dev` | **dmoraza** — Choose how the emulator reserves pages from the automatic memory pool. |
| `KYTY_AMM_SKIP_RESERVED_UNMAP` | `0` | `0`, `1` | **dmoraza, mastag** — Skip only a fully reserved span; committed memory retains barriers. |
| `KYTY_AMM_RENDERER_BATCH` | `0` | `0`, `1` | **dmoraza, mastag** — Batch disjoint direct-memory runs before releasing owners. |
| `KYTY_AMM_SKIP_PRESENT_DRAIN` | `0` | `0`, `1` | **dmoraza, mastag** — Avoid unrelated host presentation drains on uncached native ranges. |
| `KYTY_AMM_UNBIND_BATCH` | `1` | `0`, `1` | **dmoraza, mastag** — Coalesce adjacent memory owner unbinds. |
| `KYTY_AMM_POOL_FIRST_FIT` | — | `0`, `1` | **dmoraza, mastag** — Use the original first-fit allocator on the MastaG reference core. |
| `KYTY_AMM_FIRST_FIT` | — | `0`, `1` | **dmoraza, superkeka-dev** — Use first fit instead of block-aware best fit. |
| `KYTY_APR_HOST_ARCHIVE` | — | `0`, `1` | **mastag** — MastaG’s host archive read path. The consolidated core has its own archive path. |
| `KYTY_APR_ARCHIVE_CACHE` | `1` | `0`, `1` | **dmoraza, mastag** — Keep archive reader and block cache alive. |
| `KYTY_APR_ARCHIVE_COPY_ONCE` | `1` | `0`, `1` | **dmoraza** — Avoid redundant staging copies. |
| `KYTY_APR_LOOKAHEAD` | `2` | `0`, `1`, `2`, `3` | **dmoraza, mastag** — Starts reads before the game needs them. Mode 3 can also look past waits that are already satisfied. |
| `KYTY_APR_FADVISE` | `random` | `normal`, `random`, `sequential` | **dmoraza, mastag, superkeka-dev** — Buffered file access advice. |
| `KYTY_APR_READAHEAD_MB` | — | `0`, `8`, `16`, `32`, `64` | **None declared** — Optional APR read-ahead. |

### CPU and scheduling

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_EVENT_FLAG_WAKE_ALL` | — | `0`, `1` | **mastag** — MastaG compatibility experiment for event wake order. |
| `KYTY_SAVEDATA_TRANSACTIONS` | — | `0`, `1` | **mastag** — MastaG transaction mode; do not disable for titles requiring rollback. |
| `KYTYPS5_NO_SWAP` | `0` | `0`, `1` | **dmoraza, mastag, superkeka-main, superkeka-dev** — Requests a no-swap scope where supported. Gaming Mode uses its session’s memory policy. |

### Diagnostics

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_GEM_LOCK_STATS` | — | `0`, `1` | **mastag** — MastaG diagnostic lock timing. |
| `KYTY_LOG_STREAMING_TIMING` | — | `0`, `1` | **mastag** — MastaG detailed APR/AMM timing. |
| `KYTY_DIRECT_PRESENT_RGBA_TEST` | — | `0`, `1` | **mastag** — Measurement only; incorrect colors can result. |

### Frame generation

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_FRAMEGEN_HUDLESS` | — | `0`, `1` | **mastag** — MastaG A/B switch for HUD separation. |
| `KYTY_FRAMEGEN_EDGE` | — | `0`, `1` | **dmoraza** — MastaG frame generation screen-edge correction. |
| `KYTY_FRAMEGEN_PG` | — | `0`, `1` | **dmoraza** — Character and occluder correction. |
| `KYTY_FRAMEGEN_STEADY` | — | `0`, `1` | **dmoraza** — Temporal shadow correction. |
| `KYTY_FRAMEGEN_LOCAL` | — | `0`, `0.1,0.10,0.30`, `0.2,0.10,0.30`, `0.3,0.10,0.30`, `0.4,0.10,0.30`, `0.5,0.10,0.30`, `0.6,0.10,0.30`, `0.7,0.10,0.30`, `0.8,0.10,0.30`, `0.9,0.10,0.30`, `1,0.10,0.30` | **dmoraza** — Legacy combined correction strength and thresholds. |

### GPU memory management

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_NATIVE_GPU_PRESPLIT_EXACT` | `0` | `0`, `1` | **dmoraza, mastag** — Presplit partial PRT mappings before replacing them. |
| `KYTY_NATIVE_GPU_PRETOUCH` | — | `0`, `1` | **mastag** — Experimental resident-page touch worker; no proven gameplay gain. |
| `KYTY_NATIVE_GPU_PREP_THREAD` | — | `0`, `1` | **mastag** — Experimental look-ahead translator; upstream observed a stall. |
| `KYTY_NATIVE_GPU_FLUSH_FIRST` | — | `0`, `1` | **mastag** — Experimental earlier graphics delivery. |
| `KYTY_NATIVE_GPU_FLUSH_EACH` | — | `0`, `1` | **mastag** — Experimental additional submissions. |
| `KYTY_NATIVE_GPU_GARLIC` | `0` | `0`, `1` | **dmoraza, mastag** — Experimental GPU-only memory policy; upstream identified compatibility limitations. |
| `KYTY_NATIVE_GPU_KERNEL_PRT_REMAINDER` | `0` | `0`, `1` | **dmoraza, mastag** — Experimental kernel-aware partial-unmap path. |
| `KYTY_NATIVE_GPU_PRETOUCH_KB` | — | `16`, `32`, `64`, `128`, `256` | **mastag** — Size of MastaG's experimental pretouch request. |

### GPU synchronization

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_NATIVE_GPU_STREAM_VM_RENEW` | `0` | `0`, `1` | **dmoraza, mastag** — Close the stream when the GPU mapping generation changes. |
| `KYTY_NATIVE_GPU_VA_DEFER` | `0` | `0`, `1` | **dmoraza, mastag** — Publish VA mappings with deferred synchronization; may regress stability. |
| `KYTY_NATIVE_GPU_VA_EXPLICIT` | `1` | `0`, `1` | **dmoraza, mastag, superkeka-main, superkeka-dev** — Request explicit synchronization where the driver supports it. |
| `KYTY_NATIVE_GPU_VA2` | `1` | `0`, `1` | **dmoraza, superkeka-dev** — Request native capability probe for Valve's array ioctl. |
| `KYTY_NATIVE_GPU_VA_BATCH` | — | `0`, `1` | **mastag** — Share a flush across consecutive AMM mappings using kernel patch 0032. |
| `KYTY_NATIVE_GPU_VM_COMPLETION` | — | `0`, `1` | **mastag** — Alternative VM completion tracking. |
| `KYTY_NATIVE_GPU_VM_UNLOCKED_WAIT` | — | `0`, `1` | **mastag** — Alternative lock-release protocol while waiting for VM updates. |
| `KYTY_NATIVE_GPU_PRT_STRICT_FENCE` | — | `0`, `1` | **mastag** — Alternate PRT fence policy. |

### Presentation and frame pacing

| Setting | Registry baseline | Allowed values | Registered backends / purpose |
| --- | --- | --- | --- |
| `KYTY_FLIP_RATE` | — | `0`, `1`, `2` | **mastag** — MastaG guest override: every vblank, every second, every third. |
| `KYTY_VIDEO_OUT_RESOLUTION` | — | `1080`, `4k` | **mastag** — MastaG override of the reported display resolution; not a reconstruction preset. |

</details>

### Kernel capability evidence

AMDGPU GEM_VA explicit synchronization, deferred mapping completion, PRT remainder handling (`bc250_prt_remainder` / `bc250_prt_remainder_huge`), GEM_VA2 arrays and deferred TLB batching are distinct features. On kernels exposing `amdgpu.bc250_prt_remainder_huge=Y` (`7.3.7-2.481+`, patch `0040`/`0039`), Kyty skips redundant kept-part remaps automatically; older kernels retain the safe kept-part remap fallback (`KYTY_NATIVE_GPU_KEPT_REMAP=1|0` overrides both). The compatibility profile disables VA2/defer requests; other profiles probe support cleanly at startup. Valve GEM_VA2 backport research remains separate future work.

For reproducible comparisons, use the same title/build, save/scene, graphics options, clocks, compositor, storage and archive, change one setting at a time, and record rendered FPS, displayed FPS, frame-time percentiles, memory, streaming behavior and errors. A frame-generation number alone is not a renderer performance result.

## Build, source and validation

This release packages the integrated `v0.1.1` development line (`release/v0.1.1`) and preserves compatibility/reference executables where titles still rely on them. The release tag `v0.1.1` points to `63ed5a765006030973b261ec319791ffcbf0b967`. The [source archive](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-source.tar.gz) contains the complete tagged source tree including the consolidated core, Avalonia launcher, MIT HLX IPC helper, `kyty-zswap-helper`/`kyty-zswap-lease`, upscaler scanner, verified cheat bundles, and packaging tools.

To build the consolidated code from the release tag, clone the repository, check out `v0.1.1`, initialize its Git submodules, install CMake/Ninja, Clang or GCC, Vulkan, XCB, LZ4 and other development dependencies, and use the following build commands:

```bash
git clone https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-.git
cd KytyPS5-Native---BC-250-HelixSR-
git checkout v0.1.1
git submodule update --init --recursive
cmake -S . -B build-fast -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DKYTY_ZARCHIVE_LZ4=ON -DKYTY_ZARCHIVE_FAST=ON -DKYTY_PORTABLE_LIBM=ON
cmake --build build-fast --target kyty_emulator archive_file_tests
cmake -S . -B build-serial -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DKYTY_ZARCHIVE_LZ4=ON -DKYTY_ZARCHIVE_FAST=OFF -DKYTY_PORTABLE_LIBM=ON
cmake --build build-serial --target kyty_emulator archive_file_tests
make -C tools/bc250-zswap all
dotnet publish beta/launcher/src/KytyPS5.Launcher/KytyPS5.Launcher.csproj \
  -c Release -r linux-x64 --no-self-contained -o launcher-publish
```

The launcher uses .NET SDK 10. The optional HLX helper is under [`beta/hlx-helper`](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/tree/v0.1.1/beta/hlx-helper); building it needs the separately supplied vendor SDK headers described by its build script. The GPU helper source is under [`tools/bc250-lodhw`](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/tree/v0.1.1/tools/bc250-lodhw), and the optional per-game zswap shrinker helper/lease client is under [`tools/bc250-zswap`](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/tree/v0.1.1/tools/bc250-zswap). The package staging and verification tools live under [`beta/packaging`](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/tree/v0.1.1/beta/packaging).

### Validation results

| Test | Result |
| --- | --- |
| Launcher configuration | **201 / 201 checks passed**, **129 setting IDs** retained (including zswap shrinker and all Developer CPU/VA/memory controls). |
| Clean-XDG portability | Both the built `0.1.1` AppImage and extracted TAR passed `--verify`, `--doctor --json`, and `--install-zswap-helper --dry-run` in fresh empty `env -i` XDG directories; **4,422 / 4,422** `FILES.sha256` hashes matched. |
| ELF ABI audit | 263 ELF files audited; consolidated fast/serial cores (`GLIBC_2.38`), `kyty-zswap-helper` (`GLIBC_2.38`), `kyty-zswap-lease` (`GLIBC_2.34`), `KytyPS5` (`GLIBC_2.16`), and `hlx_server.exe.so` (`GLIBC_2.34`) have zero absolute `RPATH`/`RUNPATH`. |
| Audio ACM suite | `AcmConvReverbTests` **7 / 7 PASS** in both async and sync modes (including the `g_acm_fft_slots` address-reuse regression fix). |
| Zswap helper & lifecycle | `test-zswap-helper.py` **48 / 48 PASS** (validation, concurrency, SIGKILL/crash restoration, external policy preservation, helper restart recovery, unsupported kernel/disabled zswap/permission denial). |
| Archive & KYL4 scanner | `liblz4` and pure-Python `_lz4_block` fallback produce byte-identical output on KYL4 archives; real Ghost of Yōtei and Demon's Souls scans pass on packaged Python. |
| Live AppImage regressions (`7.3.7-2.481`) | Executed directly from the built `0.1.1` AppImage with opt-in `kyty-zswap-helper`: Ghost of Yōtei (consolidated, Helix FSR 4 + FSR 3 FG, `N→Y→N`, 0 faults/OOM), Demon's Souls (compat, Helix FSR 4 + FSR 3 FG, `N→Y→N`, 0 faults/OOM), ASTRO BOT (consolidated, Helix FSR 4 + FSR 3 FG, `N→N→N`, 0 faults/OOM). |

**Known limitations:** `/sys/module/zswap/parameters/shrinker_enabled` is a global kernel parameter requiring opt-in `--install-zswap-helper` for automatic per-game switching; multi-hour endurance sessions and Ultra Quality + FG memory ceilings on 16 GB boards remain outside formal guarantees; Demon's Souls' rare pre-existing startup GPU stall (exit 70) predates 0.1.1. See [VALIDATION-0.1.1.md](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md), [CHANGELOG.md](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/CHANGELOG.md), [BUILD-MANIFEST.json](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/BUILD-MANIFEST.json) and [ELF-ABI.json](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/ELF-ABI.json) for full recorded evidence.

## Support development

If you enjoy this community fork and would like to support my maintenance, testing, performance optimisation, integration, and packaging work, voluntary donations are welcome via [Ko-fi](https://ko-fi.com/davidmorazasanchez).

Donations are entirely optional and do not unlock features, builds, or priority support. The project remains free and open source. Contributions support my work on this fork, not the upstream projects. Please also consider supporting [Superkeka](https://github.com/superkeka), [MastaG](https://github.com/MastaG), [Lonewolf0622](https://github.com/lonewolf0622), and the original developers whose work makes this project possible.

## Credits and licenses

> **This is a community fork, not an independent emulator.** The original authors retain credit for their work.

| Contributor / project | Contribution |
| --- | --- |
| [Superkeka — KytyPS5-Native](https://github.com/superkeka/KytyPS5-Native) | Main native upstream, BC-250 GPU emulation and foundational native-driver work. |
| [MastaG — KytyPS5-Native](https://github.com/MastaG/KytyPS5-Native) · [BC-250 kernel](https://github.com/MastaG/linux-cachyos-bc250) | BC-250 driver, memory/streaming, audio/controller and frame-generation contributions integrated or exposed for comparison. |
| [Lonewolf0622 — HelixSR](https://github.com/lonewolf0622/HelixSR) | Original HelixSR project and reconstruction technology; optional local import, not authored by this fork. |
| [Original Kyty](https://github.com/InoriRus/Kyty) · [KytyPS5](https://github.com/KytyPS5/KytyPS5) | Original codebase and contributors, including nmzik and the wider upstream development community. |
| [Exzap — ZArchive](https://github.com/Exzap/ZArchive) | Archive format and reader foundation; Zstandard and LZ4 projects supply compression libraries. |
| [AMD FidelityFX](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK) | FSR 3.1 SDK foundation; adapted frame-generation integration. |
| [Eugenio Segala — MAKO](https://github.com/eugeniosegala/MAKO) | MAKO presentation layer for the optional user-supplied Lossless Scaling path. |
| SharpEmu frontend | Foundation for the controller-first launcher adaptation. |
| Valve, Natalie Vock, AMDGPU/DRM and Linux community | Kernel and synchronization work; current GEM_VA2 backport investigation is not a shipped feature. |

The fork integrates packaging, launcher work, native and temporal-rendering improvements and selected upstream contributions. The **Tributes & Credits** page contains the original three offline odes for Superkeka, MastaG and Lonewolf. All upstream authorship and licenses remain with their respective projects.

Native emulator and `kyty-zswap-helper` / `kyty-zswap-lease`: [GPL-2.0-only](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/blob/v0.1.1/LICENSE), with [original Kyty MIT notices](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/blob/v0.1.1/LICENSES/Kyty-MIT.txt). Launcher adaptation: GPL-2.0-or-later. Other components retain their own licenses (including MAKO GPL-3.0-or-later and the MIT HLX IPC helper). See [third-party notices](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/blob/v0.1.1/beta/packaging/THIRD-PARTY.md) and the bundled license directory. The optional HelixSR ZIP, Proton, generated DLSS network, vendor SDK headers and commercial Lossless Scaling DLL are not part of the 0.1.1 download.

## Original upstream gallery and documentation

<details>
<summary>Original upstream README, screenshots and historical build instructions</summary>

> Historical upstream documentation retained for attribution and reference. For this fork’s 0.1.1 installation and current requirements, use the sections above.

# KytyPS5-Native

PS5 games natively on the PS5 chip under Linux.

A fork of [KytyPS5](https://github.com/KytyPS5/KytyPS5) that runs PS5 games GPU work natively on the
AMD BC-250. The BC-250 has the PS5's APU ("Oberon", GPU gfx1013), so the title's command buffers
run on the hardware after a light translation, and its shaders run with small patches. Vulkan stays for
presentation and as a fallback. It will likely run on a PS5 under Linux too.

> [!IMPORTANT]
> Not affiliated with Sony Interactive Entertainment or PlayStation. No games or system software are
> distributed. Use only game files you obtained legally.

## Install

### SteamOS (recommended), Bazzite, CachyOS Handheld: Decky plugin

1. Install [Decky Loader](https://decky.xyz) and turn on its developer mode
2. Download the latest `KytyPS5-Native-*-Decky.zip` from [Releases](https://github.com/superkeka/KytyPS5-Native/releases)
3. Decky settings > Developer > Install Plugin from ZIP File
4. In the plugin: Kernel config > Apply and reboot, then Install, then pick the games folder

Games show up in the Steam library under Non-Steam as "Game (PS5)". The PS / Xbox button,
Share+Options together or F10 open the in-game menu (resume, monitoring, exit game). The plugin
keeps KytyPS5-Native and itself up to date.

<table align="center">
  <tr>
    <td align="center">
      <a href="docs/screenshots/steam-home.jpg"><img src="docs/screenshots/steam-home.jpg" width="300" alt="PS5 games on the Steam home screen"></a>
    </td>
    <td align="center">
      <a href="docs/screenshots/plugin-game-page.jpg"><img src="docs/screenshots/plugin-game-page.jpg" width="300" alt="A game's page in the plugin"></a>
    </td>
  </tr>
</table>

Each game has a page in the plugin, also opened from the game's menu in the library
(KytyPS5-Native...): its patches (cheats from the
[HEN Cheats Collection](https://github.com/TeeKay87/HEN-Cheats-Collection) made for the game's exact
version) and its add-ons, each with a switch, and the game's own settings: its present mode
(Mailbox by default; FIFO suits a game that runs faster than the display).

### Other systems

Download the latest `KytyPS5-Native-*-Linux-x86_64.tar.gz` from
[Releases](https://github.com/superkeka/KytyPS5-Native/releases) and unpack it.

```bash
sudo ./install-helper.sh   # the root helper as a service (LOD statistics, KFD TLB flushes)
./kyty_launcher
```

On the BC-250 native mode turns on by itself; `KYTY_NATIVE_GPU=0` turns it off.
`kyty_emulator --game /path/to/game` runs a game without the launcher, `kyty_emulator --help` lists
the options.

## Status

<table align="center">
  <tr>
    <td align="center">
      <strong>Gran Turismo 7</strong> (60 fps in races)<br>
      <img src="docs/screenshots/bc250-gran-turismo-7.jpg" width="300" alt="Gran Turismo 7 running natively on the BC-250">
    </td>
    <td align="center">
      <strong>ASTRO BOT</strong> (levels playable)<br>
      <img src="docs/screenshots/bc250-astro-bot.jpg" width="300" alt="ASTRO BOT running natively on the BC-250">
    </td>
  </tr>
  <tr>
    <td align="center">
      <strong>Stray</strong> (60 fps)<br>
      <img src="docs/screenshots/bc250-stray.jpg" width="300" alt="Stray running natively on the BC-250">
    </td>
    <td align="center">
      <strong>My First Gran Turismo</strong> (60 fps)<br>
      <img src="docs/screenshots/bc250-my-first-gran-turismo.jpg" width="300" alt="My First Gran Turismo running natively on the BC-250">
    </td>
  </tr>
  <tr>
    <td align="center">
      <strong>Dead Cells</strong> (60 fps)<br>
      <img src="docs/screenshots/bc250-dead-cells.jpg" width="300" alt="Dead Cells running natively on the BC-250">
    </td>
    <td align="center">
      <strong>Demon's Souls</strong> (playable)<br>
      <img src="docs/screenshots/bc250-demons-souls.jpg" width="300" alt="Demon's Souls running natively on the BC-250">
    </td>
  </tr>
</table>

## Troubleshooting

- [Ghost of Yōtei: infinite loading spinner and additional-content registrations](docs/ghost-of-yotei-additional-content.md)

## Requirements

- BC-250 with SteamOS (tested), stock or patched amdgpu
- Big games (Gran Turismo 7, Astro Bot): the modded P3.00 "Chipset Menu" BIOS with VRAM 512 MB
  (Chipset > GFX Configuration > UMA Frame Buffer Size). More VRAM takes the RAM games need.
  On the stock BIOS: `sudo ./bc250memcfg UMA_SIZE 512` with [bc250_memcfg](https://github.com/fanoush/bc250_memcfg), no flashing
- GTT 14 GiB (`ttm.pages_limit=3670016`). Without it games over 8 GiB of guest memory stall loading
- Recommended: `options amdgpu sched_policy=2 vm_update_mode=0 cwsr_enable=0`, or the patched amdgpu

The plugin sets the last two. Kernel modes and how to set them by hand: [`tools/bc250-amdgpu`](tools/bc250-amdgpu/README.md).

## Build

On SteamOS inside a [Distrobox](https://distrobox.it/) container with Clang, CMake, Ninja,
glslang and the SDL3 development libraries:

```bash
git submodule update --init --recursive
cmake -S . -B _Build/linux-no-qt -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ -DKYTY_BUILD_LAUNCHER=OFF
cmake --build _Build/linux-no-qt --target kyty_emulator --parallel
```

The helper `kyty-lodhw` is built with the emulator.

## Native backend

Code: [`src/graphics/native_gpu`](src/graphics/native_gpu).

- [Streamed DCBs](docs/native-gpu-streamed-dcbs.md): the GPU starts while the translation goes on
- [Debugging GPU hangs](docs/native-gpu-hang-debugging.md)
- [PS5 legacy GCN mode](docs/ps5-legacy-gcn-mode.md)
- [`tools/bc250-native-probe`](tools/bc250-native-probe/README.md): hardware probes
- [`tools/bc250-frame-diff`](tools/bc250-frame-diff/README.md): native and Vulkan frames compared

## License

[GNU General Public License version 2](LICENSE) (`GPL-2.0-only`). Based on
[Kyty](https://github.com/InoriRus/Kyty) (MIT, notice in [`LICENSES/Kyty-MIT.txt`](LICENSES/Kyty-MIT.txt)).
Third-party components keep their own licenses.

## Thanks

- [KytyPS5](https://github.com/KytyPS5/KytyPS5): the translation layer this fork builds on
- [InoriRus/Kyty](https://github.com/InoriRus/Kyty): the original Kyty
- [shadps4-emu/shadPS4](https://github.com/shadps4-emu/shadPS4): PS4 memory, GPU aliasing, cache
  coherency and AVPlayer reference

</details>
