#!/usr/bin/env python3
"""Offline verification for TIC 416879437 (Gaia DR4 215193568227472512)."""
import csv
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent

def main():
    with (HERE / "recentered.csv").open() as f:
        rows = list(csv.DictReader(f))
    for rad in ["1.0", "1.5", "2.0"]:
        sub = [r for r in rows if r["radius"] == rad]
        print(f"=== Aperture radius {rad} px ===")
        for sec in ["19", "59", "73"]:
            ev = [float(r["depth_e_per_s"]) for r in sub if r["sector"] == sec and r["odd"] == "0"]
            od = [float(r["depth_e_per_s"]) for r in sub if r["sector"] == sec and r["odd"] == "1"]
            ratio = statistics.median(od) / statistics.median(ev)
            sep = min(od) > max(ev)
            print(
                f"  Sector {sec}: even n={len(ev)} med={statistics.median(ev):.2f} (max={max(ev):.2f}), "
                f"odd n={len(od)} med={statistics.median(od):.2f} (min={min(od):.2f}), "
                f"odd/even={ratio:.3f}x, strict_sep={sep}"
            )

if __name__ == "__main__":
    main()
