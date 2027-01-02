# Construction estimate traps

# 24 traps. Two frontier AIs. Zero false alarms.

**Think your AI can estimate a house? Prove it.**

Estimating errors don't announce themselves. They hide — paint that
never made the bill, concrete counted twice, m² billed as m³, a stair
opening nobody deducted — and quietly drain real money on real sites.

We built two house cases from Vietnamese trade practice, loaded them
with the 24 traps that actually happen, and sent frontier models in
to hunt:

| Model | Case 1, 9 errors | Case 2, 15 errors | False alarms |
|---|---:|---:|---:|
| GPT-6.2 Sol | **9.0 caught, 9.0 fixed** | **14.8 caught, 14.8 fixed** | **0** |
| DeepSeek V4.1 Flash | 8.6 caught, 8.6 fixed | 14.4 caught, 13.6 fixed | **0** |

Near-perfect scores — and still not perfect. The errors that survived
are the interesting part. Five runs per case, identical prompt,
machine-checked scoring, raw answers published. Neither model ever
flagged a deduction the trade deliberately skips: they knew where the
real leaks were.

Terminology: quantity takeoff — bóc khối lượng;
bill of quantities (BOQ) — bảng khối lượng.

## Enter the trap

- [Case 1](cases/case-1.md) — single-storey house, 9 traps: excavation
  depth, double-counted footing concrete, reinforcement coefficient,
  undeducted openings, one-face plaster, missing paint, roof area,
  tile waste, door count.
- [Case 2](cases/case-2.md) — two-storey house, 15 traps: steel tonnage,
  an m²/m³ unit error, slab overlapping pile caps, stair components
  missing piece by piece, a total that doesn't add up.

Run your model before you open [answers/](answers/). Most people
peek. Frontier models didn't need to.

## The trade secrets inside

From the author's reviewing experience, recorded in
[docs/trade-notes.md](docs/trade-notes.md): deductions are the common
miss, duplicates concentrate at and below the ground floor, the fixed
10% waste rate belongs to brick and tile, m² versus m³ is the costliest
confusion, and the stair is hard because its shape forces extra
calculation across many components. Electrical per point, plumbing
per system.

## The test

Design fixed before running: [docs/test-design.md](docs/test-design.md).
Full results: [docs/results.md](docs/results.md). Raw data and scoring
script: [data/](data/).

## License

MIT. See [LICENSE](LICENSE). Vietnamese version: [README.vi.md](README.vi.md).

*Error patterns distilled from published research, open-source projects,
and the author's own estimating practice.*
