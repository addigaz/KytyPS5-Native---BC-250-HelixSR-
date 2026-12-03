# Beta 12 build and provenance

The release contains the selected Neon core (fast and serial ZArchive/KYL4 variants) and preserved Beta 11 compatibility backends. Runtime files have individual hashes in FILES.sha256, and binary provenance is recorded in BUILD-MANIFEST.json. The selected core was incrementally rebuilt and relinked against the previously tested Neon objects; a clean, reproducible full build on a second machine has not yet been performed. The source branch supplies the integrated changes and the stable libm ABI option. Do not treat the incremental build as bit-reproducible.

To build the consolidated core from source on a compatible Linux x86-64-v3 build host, clone the release tag and initialize submodules:

```bash
git submodule update --init --recursive
cmake -S . -B build-fast -G Ninja -DCMAKE_BUILD_TYPE=Release -DKYTY_ZARCHIVE_LZ4=ON -DKYTY_ZARCHIVE_FAST=ON -DKYTY_PORTABLE_LIBM=ON
cmake --build build-fast --target kyty_emulator
cmake -S . -B build-serial -G Ninja -DCMAKE_BUILD_TYPE=Release -DKYTY_ZARCHIVE_LZ4=ON -DKYTY_ZARCHIVE_FAST=OFF -DKYTY_PORTABLE_LIBM=ON
cmake --build build-serial --target kyty_emulator
```

CMake may fetch pinned dependency revisions. Install C/C++ toolchain, Ninja, Git, appropriate development headers, LZ4, Vulkan/XCB and other upstream dependencies. A build on a newer distribution may import newer glibc symbols beyond the stable math wrappers; check with beta/packaging/check-native-abi.py and build in an appropriate compatibility environment if targeting older distributions. The portable launcher is built with .NET 10 from beta/launcher. The MIT HLX helper sources are in beta/hlx-helper, and the LOD helper source is tools/bc250-lodhw/kyty-lodhw.c. Exact legacy backends and third-party runtime inventory are from Beta 11, whose source release remains available on the GitHub releases page.

beta/packaging/package-final.py packages an already staged AppDir, not a dependency downloader. To regenerate containers from a staged runtime, run it with AppDir and output directory, then manifest, appimage (with appimagetool), tar or zip. The older Beta 11 integration records and scripts are historical, not instructions for a fresh Beta 12 build. Third-party license notices and source links are included with the binary release.
