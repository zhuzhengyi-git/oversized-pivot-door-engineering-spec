#!/usr/bin/env python3
"""Preliminary moving-leaf weight and 40 ft High Cube container fit estimator
for oversized custom aluminium pivot entrance doors.

Interactive web version & CAD library: https://dooream.com/pivots/#calculator
Empirical 678-order benchmark: https://dooream.com/guides/2026-custom-entrance-door-sizing-and-container-logistics-benchmark/
"""

import argparse
from typing import Optional


def estimate(leaf_w_mm: int, leaf_h_mm: int, frame_w_mm: Optional[int] = None, frame_h_mm: Optional[int] = None):
    fw = frame_w_mm or leaf_w_mm
    fh = frame_h_mm or leaf_h_mm

    leaf_area = (leaf_w_mm / 1000.0) * (leaf_h_mm / 1000.0)
    unit_area = (fw / 1000.0) * (fh / 1000.0)

    leaf_kg = round(leaf_area * 25.0, 1)
    unit_kg = round(unit_area * 50.0, 1)

    crated_w = fw + 180
    crated_h = fh + 220

    if crated_w <= 2340 and crated_h <= 2597:
        container = "Tier 1: Fits upright inside standard dry 40 ft HC (2,340 x 2,597 mm rear door)"
    elif min(crated_w, crated_h) <= 2340:
        container = "Tier 2: Exceeds upright height, but fits standard dry 40 ft HC laid flat or tilted"
    else:
        if leaf_w_mm + 180 <= 2340:
            container = "Tier 3 (Resolvable): Split outer frame / sidelights into knock-down kit to fit dry 40 ft HC"
        else:
            container = "Tier 3 (Special Equipment): Both crated axes > 2,340 mm; requires 40 ft Open Top or Flat Rack"

    if leaf_kg <= 250:
        pivot = "Standard concealed offset pivot (<=250 kg) or FritsJurgens System M+ for hydraulic wind/latch control"
    elif leaf_kg <= 500:
        pivot = "FritsJurgens System M+ (Class E/F/G, <=500 kg) or 500 kg heavy-duty concealed pivot"
    elif leaf_kg <= 650:
        pivot = "Keytex / Ryobi AK-35 (<=650 kg) or bespoke project-engineered heavy pivot"
    elif leaf_kg <= 800:
        pivot = "Keytex / Ryobi AK-40A (<=800 kg) with structural floor & head verification"
    else:
        pivot = "Custom structural pivot engineering required (>800 kg)"

    return {
        "leaf_mm": f"{leaf_w_mm} x {leaf_h_mm}",
        "overall_frame_mm": f"{fw} x {fh}",
        "leaf_area_sqm": round(leaf_area, 2),
        "est_moving_leaf_kg": leaf_kg,
        "est_assembled_unit_kg": unit_kg,
        "crated_box_mm": f"{crated_w} x {crated_h}",
        "container_fit": container,
        "recommended_pivot": pivot,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Oversized Pivot Door Leaf Weight & 40ft HC Container Estimator")
    p.add_argument("--width", type=int, required=True, help="Moving door leaf width in mm (e.g. 2000)")
    p.add_argument("--height", type=int, required=True, help="Moving door leaf height in mm (e.g. 4000)")
    p.add_argument("--frame-width", type=int, default=None, help="Overall frame width incl. sidelights in mm")
    p.add_argument("--frame-height", type=int, default=None, help="Overall frame height incl. transom in mm")
    args = p.parse_args()
    res = estimate(args.width, args.height, args.frame_width, args.frame_height)
    for k, v in res.items():
        print(f"{k}: {v}")
