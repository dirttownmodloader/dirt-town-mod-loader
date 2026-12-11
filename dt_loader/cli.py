import argparse
from .manifest import ModEntry, audit_load_order, dump_profile

SAMPLE_ROSTER = [
    ModEntry("dirt_town_trainer", "1.0.1", "5.4", True),
    ModEntry("quick_switch_vehicles", "1.0.0", "5.4", True),
    ModEntry("heavy_haul_pack", "2.2.0", "data-only", True),
    ModEntry("cedar_creek_site", "1.4.0", "data-only", True),
]


def main() -> int:
    ap = argparse.ArgumentParser(description="Dirt Town Mod Loader profile checker")
    ap.add_argument("--build", default="27184849")
    args = ap.parse_args()
    report = audit_load_order(SAMPLE_ROSTER, args.build)
    print(dump_profile(report))
    return 1 if report["conflicts"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
