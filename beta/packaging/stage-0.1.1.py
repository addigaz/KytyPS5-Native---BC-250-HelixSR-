#!/usr/bin/env python3
"""Stage KytyPS5 Native BC-250 0.1.1 from the published 0.1.0 AppImage (extracted in work/AppDir-0.1.0).

Changes against 0.1.0:
- backends: kyty_emulator_native and kyty_emulator_gta_vi = kyty-0.1.1-fast, kyty_emulator_archive_compat =
  kyty-0.1.1-serial (build-release.py); the compatibility upscaler backend stays for KYTYPS5_LEGACY_UPSCALER_BACKEND=1;
- Helix helper with the hand-off (early release and early start);
- per-game zswap shrinker control (launcher setting/UI, kyty-zswap-lease wrapper, opt-in kyty-zswap-helper service);
- from the candidate worktree: AppRun, install-system.py, doctor.py, selector-relocated.sh, prepare-runtime.py, patches/ (bundled cheats), title profiles.
"""
import hashlib, json, os, shutil, subprocess as sp
from pathlib import Path

HOME = Path.home()
BASE = Path(__file__).resolve().parent
SRC_APPDIR = Path(os.environ.get('KYTY_SRC_APPDIR') or (BASE / 'work/AppDir-0.1.0'))
APPDIR = Path(os.environ.get('KYTY_STAGE_APPDIR') or (BASE / 'work/KytyPS5-Beta.AppDir'))
REPO = Path(os.environ.get('KYTY_REPO') or Path(__file__).resolve().parents[2])
BUILD = Path(os.environ.get('KYTY_BUILD') or (HOME / 'kyty/build/update-0.1.1-20261206'))
HELPER = Path(os.environ.get('KYTY_HLX_HELPER') or (HOME / 'kyty/build/hlx-handoff-20261205/helper-start'))
LAUNCHER_BUILD = Path(os.environ.get('KYTY_LAUNCHER_BUILD') or (HOME / 'kyty/build/rc-0.1.1-zswap-20261206/launcher'))
ZSWAP_BUILD = Path(os.environ.get('KYTY_ZSWAP_BUILD') or (HOME / 'kyty/build/rc-0.1.1-zswap-20261206/zswap'))
VERSION = '0.1.1'


def digest(p):
    with open(p, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def put(src, dst, mode=None):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink() or dst.exists():
        dst.unlink()
    shutil.copy2(src, dst)
    if mode is not None:
        dst.chmod(mode)


def main():
    assert (SRC_APPDIR / 'VERSION').read_text().strip() == '0.1.0'
    if APPDIR.exists():
        shutil.rmtree(APPDIR)
    sp.run(['cp', '-a', '--reflink=auto', str(SRC_APPDIR), str(APPDIR)], check=True)
    for d in [APPDIR, *[p for p in APPDIR.rglob('*') if p.is_dir() and not p.is_symlink()]]:
        d.chmod(0o755)  # --appimage-extract leaves 0700 directories; appimagetool refuses them

    commit = sp.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip()
    if sp.run(['git', 'diff', '--quiet', 'HEAD', '--', 'src', 'beta'], cwd=REPO).returncode:
        raise SystemExit('update worktree has uncommitted src/beta changes')

    elf = APPDIR / 'emulator/elf'
    fast, serial = BUILD / 'kyty-0.1.1-fast', BUILD / 'kyty-0.1.1-serial'
    for name, src in (('kyty_emulator_native', fast), ('kyty_emulator_gta_vi', fast), ('kyty_emulator_archive_compat', serial)):
        put(src, elf / name, 0o755)
    put(HELPER / 'hlx_server.exe.so', APPDIR / 'upscalers/helper/hlx_server.exe.so', 0o755)
    put(HELPER / 'hlx_server.exe', APPDIR / 'upscalers/helper/hlx_server.exe', 0o755)

    pk = REPO / 'beta/packaging'
    for name in ('AppRun', 'install-system.py', 'doctor.py', 'selector-relocated.sh', 'prepare-runtime.py',
                 'runtime-implementation.py', 'runtime-selector.sh'):
        put(pk / name, APPDIR / name, 0o755 if (name == 'AppRun' or name.endswith(('.sh', '.py'))) else 0o644)

    # Rebuilt launcher with per-game zswap shrinker setting and UI status
    if (LAUNCHER_BUILD / 'KytyPS5.dll').is_file():
        for name in ('KytyPS5.dll', 'KytyPS5.deps.json', 'KytyPS5.runtimeconfig.json', 'KytyPS5.pdb'):
            src = LAUNCHER_BUILD / name
            if src.is_file():
                put(src, APPDIR / 'launcher' / name, 0o644)

    # Narrowly scoped per-game zswap shrinker lease client & opt-in helper
    zswap_lease = ZSWAP_BUILD / 'kyty-zswap-lease'
    zswap_helper = ZSWAP_BUILD / 'kyty-zswap-helper'
    if not (zswap_lease.is_file() and zswap_helper.is_file()):
        sp.run(['make', '-C', str(REPO / 'tools/bc250-zswap'), 'all'], check=True)
        zswap_lease = REPO / 'tools/bc250-zswap/kyty-zswap-lease'
        zswap_helper = REPO / 'tools/bc250-zswap/kyty-zswap-helper'
    put(zswap_lease, APPDIR / 'bin/kyty-zswap-lease', 0o755)
    put(zswap_helper, APPDIR / 'system/kyty-zswap-helper', 0o755)
    shutil.rmtree(APPDIR / 'patches')
    for f in sorted((REPO / 'beta/patches').glob('*.json')):
        put(f, APPDIR / 'patches' / f.name, 0o644)
    for f in sorted((REPO / 'beta/title-profiles').iterdir()):
        put(f, APPDIR / 'upscalers/title-profiles' / f.name, 0o755 if f.suffix == '.py' else 0o644)
    for f in sorted((REPO / 'beta/title-defaults').glob('*.json')):
        put(f, APPDIR / 'title-defaults' / f.name, 0o644)

    for name in ('RELEASE-NOTES.md', 'VALIDATION-0.1.1.md'):
        put(REPO / name, APPDIR / name, 0o644)
    (APPDIR / 'VERSION').write_text(VERSION + '\n')
    m = json.loads((APPDIR / 'BUILD-MANIFEST.json').read_text())
    m['version'] = VERSION
    m['emulator_commit'] = commit
    m['previous_release'] = {'version': '0.1.0', 'manifest_backends': {k: v['sha256'] for k, v in m['backends'].items()}}
    for name, src, origin in (
            ('kyty_emulator_native', fast, 'build-release.py fast: 0.1.0 relink + U1/K2 (off) + P0 diagnostics + Helix hand-off + picks'),
            ('kyty_emulator_gta_vi', fast, 'same executable as kyty_emulator_native'),
            ('kyty_emulator_archive_compat', serial, 'build-release.py serial: as native, serial archive reader')):
        m['backends'][name] = dict(m['backends'].get(name, {}), sha256=digest(src), origin=origin)
    m['hlx_helper_sha256'] = digest(HELPER / 'hlx_server.exe.so')
    m['zswap_helper_sha256'] = digest(APPDIR / 'system/kyty-zswap-helper')
    m['zswap_lease_sha256'] = digest(APPDIR / 'bin/kyty-zswap-lease')
    m['changes_0_1_1'] = [
        'Every game on the consolidated backend, upscaler routes included (KYTYPS5_LEGACY_UPSCALER_BACKEND=1: 0.1.0 routing)',
        'Helix hand-off: early release and early start (KYTYPS5_HLX_EARLY=0: off)',
        'ASTRO BOT elapsed-time fix in the consolidated core',
        'Per-game zswap shrinker control (Auto/Enabled/Disabled) with opt-in kyty-zswap-helper lease service and UI status',
        'Bundled, executable-verified cheats for the five tested games; updates merge into the user file',
        'Upstream fixes: gamepad remap, SDL pad stall, save data sync, POSIX rename, CPU-time limits, built-in profile scope, GTA VI keep_taa_flag',
    ]
    (APPDIR / 'BUILD-MANIFEST.json').write_text(json.dumps(m, indent=2) + '\n')
    for p in list(APPDIR.rglob('__pycache__')):
        shutil.rmtree(p)
    print('staged', APPDIR, 'from', commit[:12])


if __name__ == '__main__':
    main()
