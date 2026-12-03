# KytyPS5 BC-250 Beta 16

KytyPS5 Beta 16 combines the native PS5 emulator for AMD BC-250 (GFX1013) with a controller-first launcher, a consolidated runtime, and direct ZArchive game loading. It targets a correctly configured CachyOS BC-250 installation on x86-64-v3.

## Quick start

```bash
chmod +x KytyPS5-BC250-Beta16-x86_64.AppImage
./KytyPS5-BC250-Beta16-x86_64.AppImage
```

Open **Add Game Folder** in the launcher and choose an extracted game directory, a supported archive, or a library directory containing either. Select a game and press **Play**. The emulator can close the launcher while playing and reopen it when the game exits. A configured host can launch as the current user, including from the graphical file manager or as a non-Steam game. An appropriate Gamescope session can manage its own display.

If AppImage mounting is unavailable, unpack the TAR and run `AppRun` from the extracted directory. The AppImage also exposes the standard `--appimage-extract-and-run` option. Verify downloads using `sha256sum -c SHA256SUMS`.

## Host requirements

Use an AMD BC-250 with a BC-250-capable AMDGPU/KFD kernel, Mesa RADV, the Vulkan loader, and read/write access to the matching DRM render node and `/dev/kfd`. The console renderer uses queue and memory features provided by the host. A display session with X11 or Xwayland, working host audio for sound, and access to input devices are needed for the corresponding features. The packaged launcher includes .NET and Python. It uses host graphics, display and C++ runtime libraries.

The package's highest direct ELF imports are glibc **2.44**, GLIBCXX **3.4.35**, and CXXABI **1.3.13**. The consolidated fast and serial cores themselves import glibc **2.38**. The compatibility graphics and MastaG reference routes account for the higher package floor. The release validation host is CachyOS BC-250 with kernel 7.3.7 and glibc 2.44. Kernel and driver capability requirements matter more than the kernel version alone. See `VALIDATION.md` for exactly what was exercised.

## Archives

| Game input | Consolidated fast reader | Consolidated serial reader |
|---|---|---|
| Extracted directory with `eboot.bin` | Yes | Yes |
| Standard ZArchive with Zstandard blocks, `.zar` | Yes | Yes |
| KYL4 ZArchive with LZ4 blocks, `.zar`, `.lz4.zar`, or `.lz4` | Yes | Yes |

Fast ZAR is a coalesced reader for standard ZArchive and KYL4. Choose **Developer Settings → Archives** for the serial reader. Both readers open archives in place, including games in a nested directory. The launcher caches only selected metadata and artwork. A standalone LZ4 stream needs conversion to a KYL4 archive. Reference executables accept extracted games or a supported standard ZArchive. Select the consolidated backend to play KYL4.

For legally obtained game data, use the Exzap ZArchive CLI for a standard archive from an extracted folder, or Packwright 1.4.3 for supported PS5 debug packages. Packwright streams supported inputs directly into a standard ZArchive. [Exzap ZArchive](https://github.com/Exzap/ZArchive) · [Packwright 1.4.3](https://github.com/itsmemac/Packwright/releases/tag/v1.4.3)

```bash
zarchive /path/to/extracted-game /path/to/game.zar
packwright convert /path/to/supported-debug.pkg --to zar -o /path/to/game.zar
packwright verify /path/to/game.zar
```

Use a converter that explicitly writes the KYL4 footer and LZ4 blocks to create `.lz4.zar` files. Packwright 1.4.3 produces standard ZArchive. No standalone KYL4 converter has been verified for redistribution with this build.

## Profiles and graphics

**Dmorazasanchez** is the recommended profile. **MastaG**, **Superkeka Main**, and **Superkeka Dev** apply different integrated runtime settings to the consolidated core. **Compatibility** selects conservative settings. **Custom** lets you override individual strategies. A game's settings can inherit the global profile. Developer Settings shows capability evidence, effective settings, legacy routes and reference executables. Experimental GPU memory options require particular driver capabilities and should be selected deliberately.

Display & Graphics offers independent render and output choices where the title supports them. Upscaling & Frame Generation includes game-native reconstruction, the supported HelixSR options, and native FSR 3.1 frame generation. Version-checked title profiles expose applicable correction, frame pacing, APR, patch and cheat controls. The DualSense PS button opens the in-game controls where supported.

### Optional HelixSR and Lossless Scaling

Game-native reconstruction works without optional components. For the HLX FSR 4 path, obtain HelixSR 3.4.1 and the compatible Proton 11 runtime used for the helper. Register the Proton `files` directory and import the official HelixSR ZIP. The importer checks the ZIP's SHA-256 and copies the runtime files into your data directory. [HelixSR 3.4.1](https://github.com/lonewolf0622/HelixSR/releases/tag/v3.4.1)

```bash
./KytyPS5-BC250-Beta16-x86_64.AppImage --import-upscalers \
  --proton /path/to/Proton/files --helix-zip /path/to/HelixSR-3.4.1.zip
./KytyPS5-BC250-Beta16-x86_64.AppImage --setup-helix-dlss /path/to/HelixSR-3.4.1.zip
```

Run the second command only to build the optional DLSS Model E files locally through HelixSR's setup. If optional files are missing, the game log records the requested reconstruction method and the effective game-native fallback. The selected profile stays saved. For Lossless Scaling, supply your own compatible `Lossless.dll` with `--setup-lossless /path/to/Lossless.dll`, or use a detected Steam installation.

## Troubleshooting and updates

`--doctor` reads host capabilities without starting a game. `--collect-report` creates a local diagnostic archive. If a hardware-dependent path fails, use the runtime log and the Developer Settings capability view to distinguish driver support from an unsupported option. If an archive fails, check that it is complete and uses a supported footer and codec. Safe Launch selects the serial reader and disables optional graphics injection for that launch.

Optional host administration is separate. Use `--prepare-system --status` or `--prepare-system --dry-run` to inspect the existing helper and presets. Applying the presets requires administrator access and a reboot. Review the proposed changes before using them.

Replace the AppImage to update. With default XDG paths, the launcher uses:

- `~/.config/KytyPS5-Beta` for settings and profiles.
- `~/.local/share/KytyPS5-Beta/runtime/_SaveData` for game saves.
- `~/.local/share/KytyPS5-Beta` for other game data, including patches and optional imports.
- `~/.cache/KytyPS5-Beta` for archive metadata and artwork.
- `~/.local/state/KytyPS5-Beta` for diagnostics and launch logs.

The active XDG roots override these defaults. Back up the data and settings before moving them to another machine.

## Contributors

Based on the original Kyty work, Superkeka's KytyPS5-Native project, MastaG's BC-250 additions, and Lonewolf0622's HelixSR. **Tributes & Credits** contains the three original odes and the formal credits offline. See [SOURCE-PROVENANCE.md](SOURCE-PROVENANCE.md) and [THIRD-PARTY.md](beta/packaging/THIRD-PARTY.md).
