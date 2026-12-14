# Oversized Pivot & Armoured Entrance Door Engineering Reference (2026 Dataset)

Open architectural specification reference, empirical sizing dataset, and moving-leaf / container-clearance calculator for oversized custom aluminium entrance doors (up to 4,000 × 8,000 mm offset pivot and 3,000 × 6,000 mm double doors).

Published by the engineering desk at **Dooream** (Zhejiang Jingyi Door Industry Co., Ltd., Wuyi County, Zhejiang, China) — [dooream.com](https://dooream.com/).

- **Interactive Web Calculator (Leaf Weight & 40 ft HC Container Fit):** https://dooream.com/pivots/#calculator
- **Full 2026 Sizing & Container Logistics Benchmark Report (678 Shop Drawings + 271 Inquiries):** https://dooream.com/guides/2026-custom-entrance-door-sizing-and-container-logistics-benchmark/
- **CNAS / ILAC-MRA Nine-Stage Liquid Fluorocarbon Coating Test Data:** https://dooream.com/fluorocarbon-coating/
- **Architect Specification Desk & 2027 Signature Collection:** https://dooream.com/architects/

---

## 1. Empirical Sizing & Container Clearance Summary (May–Dec 2026)

Data anonymised from **678 factory custom shop drawings** (616 complete W × H pairs) and **271 overseas technical inquiry threads** (56 explicit project opening dimensions). Export crating allowance used: **+180 mm width, +220 mm height** (ISPM 15 heat-treated timber crating and corner bracing), checked against standard **40 ft High Cube dry container** rear door clearance (**2,340 mm W × 2,597 mm H**).

| Metric | Factory Shop Drawings (n = 616) | Overseas Buyer Inquiries (n = 56) | Engineering Takeaway |
|---|---:|---:|---|
| Median door height | 2,650 mm | 2,515 mm | Surpasses 2,100 mm residential catalogue norms |
| 90th-percentile (P90) height | 3,170 mm | 5,000 mm | Export villa portals push significantly taller |
| Tallest recorded commission | 5,880 mm | 7,672 mm | Requires structural head deflection check & site crane |
| Share ≥ 2,400 mm tall | 73.4% | 73.2% | Standard 3-hinge hardware is routinely undersized |
| Share ≥ 3,000 mm tall | 17.9% | 33.9% | 1 in 3 export openings specify 3 m+ portals |
| Share ≥ 4,000 mm tall | 0.2% | 21.4% | >1 in 5 export dimension requests exceed 4 m |
| Exceeds 40 ft HC upright door height (crated) | **76.9%** | **80.4%** | Must verify flat-pack / tilted-rack or split-frame early |
| Fits dry 40 ft HC laid flat / tilted (Tier 2) | 41.3% | 55.4% | Narrower crated side ≤ 2,340 mm avoids Open Top freight |
| Exceeds 2,340 mm on both crated axes (Tier 3) | 35.6% | 25.0% | Requires knock-down split frame, Open Top, or Flat Rack |

See [`data/2026-custom-door-sizing-benchmark.csv`](data/2026-custom-door-sizing-benchmark.csv) for machine-readable CSV data.

---

## 2. Moving-Leaf Weight & Concealed Pivot Selection

A common early-design error is confusing **assembled unit weight** (leaf + fixed armoured frame, roughly **50 kg/m²**) with **moving-leaf weight** borne by the pivot hinge (roughly **25 kg/m²** for standard aluminium armoured construction, subject to final shop-drawing verification for heavy stone, glazing or deep relief).

| Moving-Leaf Weight Band | Concealed Pivot Hardware Tier | Typical Door Envelope | Notes |
|---|---|---|---|
| ≤ 250 kg | Standard concealed offset pivot | Up to ~1,800 × 3,200 mm | Residential standard-height offset pivots |
| ≤ 500 kg | **FritsJurgens System M+ / Fx / One** (Class E/F/G) or heavy-duty concealed pivot (≤ 500 kg) | Up to ~2,400 × 4,500 mm | 3-valve hydraulic speed, wind backcheck & latch control on System M+ |
| > 500 kg to 650 kg | **Keytex / Ryobi AK-35** (or project-engineered heavy pivot) | Monumental 3,000 × 5,500 mm+ | Floor-recessed heavy structural pivot |
| > 650 kg to 800 kg | **Keytex / Ryobi AK-40A** (or bespoke project engineering) | Up to 4,000 × 8,000 mm | Requires verified slab anchor & structural head check |

See [`data/pivot-hardware-load-matrix.json`](data/pivot-hardware-load-matrix.json) and run the CLI estimator:

```bash
python3 scripts/pivot_leaf_weight_calc.py --width 2400 --height 4500 --frame-width 4400
```

For interactive sizing, swing-clearance geometry and downloadable original hardware CAD PDFs, use:
**https://dooream.com/pivots/#calculator**

---

## 3. Eight-Sheet Architect CAD Submittal Checklist

Before releasing a custom oversized pivot entrance door to CNC milling, verify all eight coordinated sheets:

1. **Key plan at opening** (wall thickness, reveal depth, pivot setback, 90° net clear passage width)
2. **Exterior & interior elevations** (dual-face finish callouts, pull height, keypad / concealed reader coordinates)
3. **Vertical section through threshold & finished floor datum** (screed / underfloor heating depth clearance)
4. **Vertical section through structural head / lintel** (maximum deflection vs 4–10 mm top working gap)
5. **Horizontal section through pivot jamb** (axis setback, weatherseal contact, wall-return handle clearance)
6. **Horizontal section through lock jamb** (multipoint strike pockets, electric-strike / 12 V cable conduit)
7. **Enlarged 1:2 or 1:1 floor-plate & top-pivot detail** (anchor depth, top-pivot Ø7.5 mm cable routing if motorised)
8. **Numbered hardware & coating schedule** (pivot class, multipoint lock, CNAS-tested fluorocarbon swatch code)

Detailed walkthrough: https://dooream.com/guides/pivot-door-technical-drawings-cad-details/

---

## 4. Exterior Coating Laboratory Benchmarks (HG/T 3792-2014 Type III)

Summary from independent CNAS / ILAC-MRA accredited lab testing on the two-component crosslinked architectural fluorocarbon system used across Dooream's nine-stage oven-cured coating line (~180–200 °C, three oven cures):

- **Artificial accelerated weathering:** 3,000 hours continuous UV & moisture cycle
- **Neutral salt-spray resistance:** 1,000 hours — no blistering, rusting, or peeling
- **Damp-heat resistance:** 1,000 hours elevated heat & humidity — no blistering, rusting, or peeling
- **Gloss control range:** 6 GU ultra-matt to 65 GU semi-gloss

Full coating specification & 50 coded swatches: https://dooream.com/fluorocarbon-coating/

---

## License

Data tables and calculator scripts are released under the MIT License for architects, facade consultants, and door specifiers.
