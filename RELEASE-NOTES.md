# KytyPS5 BC-250 Beta 16

Beta 16 combines the controller-first launcher and consolidated native renderer in a portable package for a correctly configured CachyOS BC-250 host.

## What’s in Beta 16

- **Game library** opens extracted directories, standard ZArchive and KYL4 directly. Both consolidated archive readers support both codecs. Valid KYL4 files can use `.lz4`, `.lz4.zar` or `.zar`.
- **Performance profiles** include Dmorazasanchez, MastaG, Superkeka Main, Superkeka Dev, Compatibility and Custom. The launcher can compare their allocation, synchronization and streaming strategies.
- **Graphics settings** include separate render and reconstruction output controls where supported, game-native reconstruction, optional HelixSR FSR 4 and DLSS Model E, and native FSR 3.1 frame generation. The optional Lossless Scaling path supports Fixed 2× and Adaptive 60 FPS with a user-supplied DLL.
- **Per-game controls** include version-checked patches and frame-generation corrections where available, DualSense PS-button controls, and launcher shutdown during play followed by automatic reopening.
- **Offline credits** include the three original contributor odes.

## Setup and support

The guide covers first launch, Steam and Gamescope entry points, library setup, profile selection, resolution and frame-generation controls, optional HelixSR and Proton import, DLSS preparation, troubleshooting, and saves. [Beta 16 user guide](https://github.com/dmorazasanchez/KytyPS5-Native-beta/blob/release/2026.12.03-beta16/README.md)

The candidate passed 189 launcher checks through the renamed AppImage, extract-and-run and the extracted TAR. Validation also covered synthetic archive playback paths and byte equality, isolated home directories, Gamescope, DualSense and a supervised runtime handoff. Live gameplay testing remains pending. [Validation report](https://github.com/dmorazasanchez/KytyPS5-Native-beta/blob/release/2026.12.03-beta16/VALIDATION.md)

This draft accompanies the source branch. Binary publication is pending reconciliation of the inherited compatibility graphics build’s exact source-to-object mapping and link inputs. [Source provenance](https://github.com/dmorazasanchez/KytyPS5-Native-beta/blob/release/2026.12.03-beta16/SOURCE-PROVENANCE.md)
