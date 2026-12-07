# KytyPS5 Native BC-250 0.1.1

A community fork of **[Superkeka's KytyPS5-Native](https://github.com/superkeka/KytyPS5-Native)**, integrating [MastaG's BC-250 work](https://github.com/MastaG/KytyPS5-Native), [Lonewolf's HelixSR](https://github.com/lonewolf0622/HelixSR), and our own performance, graphics, compatibility and launcher improvements.

Built for AMD BC-250 on Linux, with a controller-friendly launcher, portable packaging and direct archive playback.

[**Download 0.1.1**](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/tag/v0.1.1) · [Report an issue](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/issues) · [Upstream](https://github.com/superkeka/KytyPS5-Native)

[![Support me on Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20development-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/davidmorazasanchez)

*Enjoying the project? Voluntary donations help support continued development and hardware testing.*

[Quick start](#quick-start) · [Features](#features) · [Requirements](#requirements) · [Tested games](#tested-games-and-compatibility) · [Documentation](#documentation) · [Credits](#credits-and-licenses)

> [!IMPORTANT]
> This is a community project, not affiliated with Sony or PlayStation. No games, firmware, keys, saves, proprietary neural models or commercial Lossless Scaling DLLs are supplied. Use legally obtained game data. Compatibility varies by title and hardware.

## Downloads

| Release asset | Size | Description |
| --- | ---: | --- |
| [AppImage](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage) | 239 MiB | Recommended single-file Linux application. |
| [Portable TAR](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-x86_64.tar.gz) | 293 MiB | Same runtime in an extracted folder, without FUSE. |
| [Source archive](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/KytyPS5-Native-BC-250-0.1.1-source.tar.gz) | 25 MiB | Complete tagged `v0.1.1` source tree (`release/v0.1.1`). |
| [SHA256SUMS](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/SHA256SUMS) | — | Verify the downloads. |
| [Release notes](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/RELEASE-NOTES.md) · [Changelog](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/CHANGELOG.md) · [Validation](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md) | — | Scope of testing, changes, and known limitations. |
| [Build manifest](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/BUILD-MANIFEST.json) · [ELF ABI audit](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/ELF-ABI.json) | — | Exact binary identities and library version requirements. |

Previous builds remain available in [release history](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases).

## Quick start

1. Download the AppImage and SHA256SUMS. Check the download and make it executable:
   ```bash
   chmod +x KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage
   ./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage
   ```
2. In the launcher, select **Add Game Folder** and choose a game directory, a supported archive, or the parent folder of your library.
3. Start with the **Dmorazasanchez** performance profile, **Game default** reconstruction and frame generation **Off**. Select a game and press **Play**.
4. To configure HelixSR, follow the [graphics guide](docs/GRAPHICS.md#set-up-optional-helixsr). For optional host preparation and dedicated gaming mode, see [installation](docs/INSTALLATION.md).

The launcher works as a normal user. If FUSE is unavailable, extract the portable TAR and run `AppRun`, or use the AppImage's `--appimage-extract-and-run` option.

## Features

- **Native BC-250 rendering:** consolidated GPU backend, AMM GTT reclamation, deferred VA synchronization, PS5 CPU layout with opt-in real-time priorities, and automatic kernel capability detection.
- **HelixSR and frame generation:** optional Vulkan-first FSR 4 and DLSS Model E reconstruction, early hand-off, depth/motion/history inputs, 32-phase jitter and native FSR 3.1 frame interpolation with configurable corrections. Supported profiles are title- and version-dependent.
- **Game library:** folder, ZAR, fast ZAR and KYL4/LZ4 playback; parallel and serial readers; game artwork, version-checked patches and per-game profiles.
- **Controller-first launcher:** global and per-game graphics settings, PS button in-game controls where supported, performance profiles, advanced developer options and separate reference engines.
- **Memory and stability:** optional per-game zswap shrinker lease helper with automatic restoration, safe old-kernel mapping fallback, improved audio processing and save compatibility.
- **Portable deployment:** AppImage and TAR, clean-XDG verified, optional dedicated Gamescope gaming mode and diagnostic tools.

See the [changelog](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/CHANGELOG.md) for the full list of 0.1.1 changes.

## Requirements

| Component | Recommended / required |
| --- | --- |
| Hardware | AMD BC-250, x86-64-v3; validated with 40 CUs |
| Linux | CachyOS is the validated 0.1.1 target; other distributions must meet driver and ABI requirements |
| GPU | BC-250-capable AMDGPU/KFD kernel, Mesa RADV, Vulkan, render-node and KFD access |
| Memory | 512 MiB VRAM and 14 GiB GTT validated on a 16 GB board; suitable host swap policy |
| Userspace | Full bundle requires glibc 2.44, GLIBCXX 3.4.35 and CXXABI 1.3.13; consolidated cores require glibc 2.38 |
| Display | X11 or Xwayland-enabled session |

Run the built-in system check before adjusting your host:

```bash
./KytyPS5-Native-BC-250-0.1.1-x86_64.AppImage --doctor
```

See [installation and host setup](docs/INSTALLATION.md) for recommended kernel parameters, safe preparation, optional helper installation and recovery. No automatic overclock or firmware flashing is required. The package is not validated on every Linux distribution.

## Graphics and performance

Use **Game default** for the baseline. Optional HelixSR can be imported and DLSS Model E built locally with a compatible Proton Wine 11 runtime; required third-party files are not included. Once set up, choose a supported reconstruction preset.

| Preset | Typical internal size for 4K output |
| --- | --- |
| Performance | 1920 × 1080 |
| Balanced | 2304 × 1296 |
| Quality | 2560 × 1440 |

Start with Performance for demanding titles and compare with FG disabled before increasing resolution. FSR 3.1 2× can present around 60 FPS from a 30 FPS render rate; it does not double game simulation performance. Only one frame generator should be active. Unsupported reconstruction routes fall back to game graphics.

The **[graphics guide](docs/GRAPHICS.md)** covers Helix setup, motion correction and optional Lossless Scaling. The **[performance guide](docs/PERFORMANCE.md)** explains the Dmorazasanchez, MastaG, Superkeka, Compatibility and Custom profiles, and advanced runtime controls.

## Tested games and compatibility

Historical gameplay observations on BC-250; these are not guaranteed frame rates. See the [compatibility guide](docs/COMPATIBILITY.md) and [validation report](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md) for tested versions, routes and limitations.

| Game | Historical gameplay observations |
| --- | --- |
| <a href="https://www.playstation.com/en-us/games/astro-bot/"><img src="https://image.api.playstation.com/vulcan/ap/rnd/202406/0500/8f15268257b878597757fcc5f2c9545840867bc71fc863b1.png?w=400" width="96" height="96" alt="ASTRO BOT cover"></a><br>**ASTRO BOT** | 60 FPS. Helix improved image quality in my test. |
| <a href="https://www.playstation.com/en-us/games/demons-souls/"><img src="https://image.api.playstation.com/vulcan/img/rnd/202011/1717/GemRaOZaCMhGxQ9dRhnQQyT5.png?w=400" width="96" height="96" alt="Demon’s Souls cover"></a><br>**Demon’s Souls** | Performance ran at 60 FPS. Cinematic ran at 30 FPS, or 60 FPS with frame generation. Helix improved image quality in my test. |
| <a href="https://www.playstation.com/en-us/games/ghost-of-yotei/"><img src="https://image.api.playstation.com/vulcan/ap/rnd/202607/2723/890df32c227f619c5bd80e9f34ba2be53d0fea4b1615adee.png?w=400" width="96" height="96" alt="Ghost of Yōtei cover"></a><br>**Ghost of Yōtei** | Performance ran at 60 FPS. Quality and Ray Tracing each ran at 30 FPS, or 60 FPS with frame generation. |
| <a href="https://www.playstation.com/en-us/games/marvels-wolverine/"><img src="https://image.api.playstation.com/vulcan/ap/rnd/202605/2215/a69481c5fa50fe19f42896d84fb7cbf37ab8646801a93322.png?w=400" width="96" height="96" alt="Marvel’s Wolverine cover"></a><br>**Marvel’s Wolverine** | Performance ran at 60 FPS. Fidelity ran at 30 FPS, or 60 FPS with frame generation. I played past the spot that previously crashed. |

<details>
<summary>Original upstream screenshots</summary>

These screenshots are from the upstream project, not new 0.1.1 benchmarks.

<table>
<tr>
<td align="center"><img src="docs/screenshots/bc250-gran-turismo-7.jpg" width="300" alt="Gran Turismo 7"><br>Gran Turismo 7</td>
<td align="center"><img src="docs/screenshots/bc250-astro-bot.jpg" width="300" alt="ASTRO BOT"><br>ASTRO BOT</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/bc250-stray.jpg" width="300" alt="Stray"><br>Stray</td>
<td align="center"><img src="docs/screenshots/bc250-demons-souls.jpg" width="300" alt="Demon's Souls"><br>Demon's Souls</td>
</tr>
</table>

[Upstream gallery and documentation](https://github.com/superkeka/KytyPS5-Native)

</details>

## Validation and limitations

0.1.1 was validated on CachyOS with kernel `7.3.7-2.481-cachyos-bc250`. Launcher self-tests passed **201/201**, audio reverb tests **7/7** in both modes, zswap helper tests **48/48**, and clean-XDG package verification matched **4,422/4,422** file hashes. Live AppImage tests verified active Helix FSR 4 and FSR 3.1 FG on Ghost of Yōtei, Demon's Souls and ASTRO BOT without GPU faults or OOM in those runs.

Other distributions, multi-hour endurance and higher-resolution FG memory ceilings remain outside formal guarantees. Demon's Souls retains a rare pre-existing startup stall. See [validation](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/releases/download/v0.1.1/VALIDATION-0.1.1.md) for details.

## Documentation

| Guide | What it covers |
| --- | --- |
| [Installation](docs/INSTALLATION.md) | Requirements, kernel configuration, memory, optional helpers, gaming mode |
| [Graphics](docs/GRAPHICS.md) | HelixSR installation, DLSS, FSR, render presets, frame generation |
| [Performance](docs/PERFORMANCE.md) | Profiles, CPU scheduling, GPU synchronization, AMM/APR, developer settings |
| [Compatibility](docs/COMPATIBILITY.md) | Tested titles, game versions, archive formats, patches and DLC |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Diagnostics, save locations, backup, updates and recovery |
| [Build](docs/BUILD.md) | Source compilation, packaging, reproducibility and validation |

The [previous full README](https://github.com/dmorazasanchez/KytyPS5-Native---BC-250-HelixSR-/blob/6cb7d0e8f683ffdf8ae90273c3829cd6ad964fc4/README.md) remains available for historical reference.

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
