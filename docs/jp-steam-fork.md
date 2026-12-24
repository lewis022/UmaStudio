# Japanese Steam compatibility fork

## Fork identity and attribution

This is an **unofficial third-party fork** of
[oHaruki/UmaStudio](https://github.com/oHaruki/UmaStudio), maintained by
[lewis022](https://github.com/lewis022). It is not an official upstream release
and is not affiliated with or endorsed by upstream.

The fork is based on upstream **v0.3.0**, commit
`68a48104ea60c679f8dcf7d26e1fe0c781b9eb39`.

The Japanese Steam compatibility changes and release preparation were made
with **AI assistance (DeepSeek, via DeepSeek Harness)**. The modified runtime
modules are `viewer/gamepaths.py`, `viewer/offline.py`, and
`viewer/cyspring.py`. The project remains licensed under GPL-3.0.

## What was incompatible

The upstream writer looks for the Global edition's
`UmamusumePrettyDerby_Data\Plugins\x86_64\CySpringPlugin.dll`. The Japanese
Steam edition is installed as `UmamusumePrettyDerby_Jpn`, and its downloaded
data lives under `UmamusumePrettyDerby_Jpn_Data\Persistent`. In addition, its
`meta` manifest is encrypted with a newer key derivation, and its protected
`GameAssembly.dll` means the old metadata-file path is not available on disk.

## Changes

### `viewer/gamepaths.py`

- Recognises both known `*_Data` folders, preferring the Japanese edition when
  both are present, and also discovers other `*_Data` folders in an install.
- Scans Steam library folders for either edition instead of hardcoding the
  Global directory name.
- Accepts an install folder, its `_Data` folder, its `Persistent` folder (the
  one containing `meta`), or the old LocalLow folder when choosing manually.
- Preserves the existing cache/settings API and the `DATA_DIR` name.

### `viewer/offline.py`

- Derives the SQLite3MC database key from the `sqlite3mcKey` value in the
  user's own `resources.assets`, using the newer XOR derivation and falling
  back to the raw key for older installs.
- Opens the manifest using the bundled SQLite3MC 2.8.0 DLL
  (`sqlite3mc_x64.dll`), configured for the cipher recorded by the game (with
  ChaCha20 as the default).
- Tries a published 11-byte community bundle key before runtime candidates,
  because `il2cpp_data/Metadata/global-metadata.dat` is not available as a
  plain file on the protected Japanese build. The selected key is still
  checked by decrypting a real downloaded bundle.
- Gives a useful error if neither configuration works.

The DLL is included unmodified under `viewer/` and in the release zip. Its
SHA-256 is `a554d510a24b3d1b8465ea1a050cb749cd91ad83cba09db04707e0235a3a9427`.
It is covered by `viewer/SQLite3MultipleCiphers-LICENSE.txt`.

### `viewer/cyspring.py`

The Japanese build's native CySpring plugin requires the running game's
native environment; loading it into the standalone viewer raises Windows
error 1114. This fork therefore substitutes a small interface-compatible
fallback that reports no spring bones and performs no simulation.

**Limitation:** hair and cloth spring motion/collisions are disabled. Hair and
cloth remain in their skinned/animated pose. Character models, textures,
expressions, poses, motion, stages, and props continue to use the game data.

## Validation

Validated with the local Japanese Steam installation on Windows and the
release commit's source/EXE:

- Source integration (`viewer/offline.py` and upstream `viewer/umadata.py`):
  read the installed `meta` database, returned **377,169** manifest rows,
  selected the bundle key by opening real data, reported `source=game`, and
  listed **1,427** character entries.
- Packaged EXE: embedded bytecode for the three changed modules was compared
  with the committed source; all code objects and line tables matched.
- Packaged EXE launched normally, `/api/status` reported `ready=true` with the
  Japanese install and `Persistent` data paths, and `/api/charas` returned the
  character list.
- Interactive UI check: opened the picker and rendered a converted character
  in the viewport. The no-op physics fallback answered without the previous
  native-load error.

These are targeted compatibility checks, not a full regression test of every
upstream feature. Export formats, Blender integration, the Global edition,
CPU/GPU configurations other than the test machine, and all characters were
not exhaustively tested. Spring physics is intentionally absent.

## Build provenance

The release executable was built from the fork's source files using Python
3.12.3 and PyInstaller 6.22.3. The build replaces the changed modules inside
the PYZ archive of the original v0.3.0 executable, preserving upstream's
bootloader, archive options, and unchanged modules. The release runtime adds
the unmodified SQLite3MC DLL and omits generated `__pycache__` files.

- Upstream v0.3.0 zip SHA-256:
  `6ba208fce39d4b20b3b9e112b8d1863e40aeaed5c02d90047557f8fffa58843f`
- Fork release EXE SHA-256:
  `dc1df8abe695df7149bdd6c78b1d1ffe841b52d4173412389389035a0e2706c9`

The fork does not distribute game assets, database files, or account data.
