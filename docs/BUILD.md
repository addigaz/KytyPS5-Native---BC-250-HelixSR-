# Building and validating 0.1.1

[← Project README](../README.md) · [Documentation index](../README.md#documentation)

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
