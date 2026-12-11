from dataclasses import dataclass, asdict
import hashlib
import json

SUPPORTED_STEAM_BUILDS = ("27184849", "27140611", "6567e33bb70c")


@dataclass(frozen=True)
class ModEntry:
    mod_id: str
    version: str
    lua_api: str
    enabled: bool = True
    uses_chainload_dll: bool = False


def audit_load_order(entries: list[ModEntry], steam_build: str) -> dict:
    seen: set[str] = set()
    conflicts: list[str] = []
    active: list[ModEntry] = []

    for item in entries:
        if item.mod_id in seen:
            conflicts.append(f"duplicate mod_id: {item.mod_id}")
        seen.add(item.mod_id)
        if item.enabled:
            if item.lua_api not in ("5.4", "data-only"):
                conflicts.append(f"{item.mod_id}: unsupported Lua API '{item.lua_api}'")
            active.append(item)

    fingerprint_src = "|".join(f"{m.mod_id}@{m.version}" for m in sorted(active, key=lambda x: x.mod_id))
    share_hash = hashlib.sha256(fingerprint_src.encode("utf-8")).hexdigest()[:16]

    return {
        "steam_app_id": 5275590,
        "steam_build": steam_build,
        "build_verified": steam_build in SUPPORTED_STEAM_BUILDS,
        "active_count": len(active),
        "coop_share_code": f"DT-{share_hash.upper()}",
        "conflicts": conflicts,
        "mods": [asdict(m) for m in active],
    }


def dump_profile(report: dict) -> str:
    return json.dumps(report, indent=2)
