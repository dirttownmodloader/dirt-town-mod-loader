# dirt-town-mod-loader

Non-destructive mod manifest verifier and profile CLI in **Python** for **Dirt Town** (Steam App ID `5275590`)—supporting drop-in `mods/` packages, sandboxed **Lua 5.4 SDK** plugins, native in-game **ESC -> MODS** toggle panels (`Ctrl+F10`), live per-mod `config.toml` sliders, and companion `version.dll` chainloading without patching core game binaries.

<p align="center">
<img width="1280" height="720" alt="images1" src="https://github.com/user-attachments/assets/60caa4cb-fb51-41af-9506-6a41b578136e" />
<img width="507" height="631" alt="images2" src="https://github.com/user-attachments/assets/4d182b93-79e2-4c3b-b1b1-22025fba7015" />


## Non-Destructive Mod Profiles & Lua 5.4 Validation

- **Manifest & Load-Order Checker (`dt_loader/manifest.py`)** — scans unpacked folders and `.zip` packages under `mods/`, detects duplicate vehicle/machine IDs (`heavy_haul`, `dump_truck`, `cedar_creek`), and blocks legacy conflicting `version.dll` drops.
- **Co-Op Profile Exporter (`dt_loader/cli.py`)** — hashes enabled mod sets against Steam staging builds (`27184849`, `27140...`) so multiplayer hosts share identical machine rosters.
<img width="1280" height="720" alt="images3" src="https://github.com/user-attachments/assets/73540d32-3c6b-43c3-a207-2159459997eb" />

```bash
python -m dt_loader.cli --mods-dir "./mods" --build 27184849 --export-profile coop_heavy_haul.json
```

<p align="center">
<img width="1280" height="720" alt="images4" src="https://github.com/user-attachments/assets/48ececa4-cee3-4994-8960-f5c8841e2f86" />

## Custom Machinery, Minimap HUD & Store Entries

Mods register custom store machinery, analog vector canvas gauges (`ui.canvas`), circular site minimaps (`site_minimap`), and vehicle quick-switching (`Tab` / `Shift+Tab`) cleanly inside `configs/modloader_v08.toml`.

<p align="center">
<img width="1280" height="720" alt="images5" src="https://github.com/user-attachments/assets/77cb268d-1fa9-4bfb-bf07-041ac592e324" />
