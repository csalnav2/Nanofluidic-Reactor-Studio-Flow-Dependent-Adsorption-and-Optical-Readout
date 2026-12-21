"""Verify and display a frozen, reduced simulation summary. No solver."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GEOMETRIES = ("Straight cylinder", "Helix", "Torus through-flow", "Torus closed loop")
SPEEDS = (0.25, 0.5, 1.0, 2.0, 4.0)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load():
    with (ROOT / "pass_summary.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def valid(rows):
    expected = {(g, s) for g in GEOMETRIES for s in SPEEDS}
    actual = {(r["geometry"], float(r["speed_x"])) for r in rows}
    if len(rows) != len(expected) or actual != expected:
        raise ValueError("Expected one archived row per geometry and speed.")
    for row in rows:
        g = row["geometry"]
        is_closed = g == GEOMETRIES[-1]
        if row["closed_loop"] != str(is_closed):
            raise ValueError(f"Incorrect topology flag: {g}")
        pct, bound, dose, rate, elapsed = (
            float(row[k])
            for k in ("bound_percent", "surface_bound_mol", "dose_mol",
                      "mean_net_uptake_mol_s", "nominal_transit_s")
        )
        if not all(math.isfinite(v) and v > 0 for v in (pct, bound, dose, rate, elapsed)) or pct > 100:
            raise ValueError(f"Invalid mass, time, or percentage: {g}")
        if not math.isclose(pct, 100 * bound / dose, rel_tol=1e-12):
            raise ValueError(f"Capture accounting mismatch: {g}")
        if not math.isclose(rate, bound / elapsed, rel_tol=1e-12):
            raise ValueError(f"Net uptake normalization mismatch: {g}")


def verify_manifest():
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        fingerprint, name = line.split("  ", 1)
        if Path(name).name != name or sha(ROOT / name) != fingerprint:
            raise ValueError(f"Checksum mismatch: {name}")
    data = json.loads((ROOT / "PROVENANCE.json").read_text(encoding="utf-8"))
    if sha(ROOT / "pass_summary.csv") != data["published_summary"]["sha256"]:
        raise ValueError("Summary differs from its provenance record.")


def show(rows, geom):
    chosen = sorted((r for r in rows if r["geometry"] == geom), key=lambda r: float(r["speed_x"]))
    closed = chosen[0]["closed_loop"] == "True"
    print(geom + (" | bolus, first nominal lap; not continuous throughput" if closed
                  else " | open channel, after one feed volume"))
    print("speed x    bound %   net mol/s")
    for row in chosen:
        print(f'{float(row["speed_x"]):7g}   {float(row["bound_percent"]):8.4f}   '
              f'{float(row["mean_net_uptake_mol_s"]):.6e}')
    if not closed:
        ratio = float(chosen[-1]["mean_net_uptake_mol_s"]) / float(chosen[0]["mean_net_uptake_mol_s"])
        print(f"Highest/lowest mean uptake ratio: {ratio:.4f}x")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--geometry", choices=GEOMETRIES, help="Print one scenario instead of all.")
    parser.add_argument("--verify", action="store_true", help="Also check package SHA-256 hashes.")
    args = parser.parse_args()
    try:
        if args.verify:
            verify_manifest()
        rows = load()
        valid(rows)
    except (OSError, KeyError, ValueError, ZeroDivisionError) as exc:
        parser.exit(1, f"Preview check failed: {exc}\n")
    print("ARCHIVED SIMULATION ONLY | absolute modeled flow is not physically calibrated.")
    if args.verify:
        print("Verified checksums and derived quantities for all 20 rows.")
    for g in (args.geometry,) if args.geometry else GEOMETRIES:
        show(rows, g)


if __name__ == "__main__":
    main()
