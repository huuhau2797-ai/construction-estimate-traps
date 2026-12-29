# Construction estimate traps

Can an AI model review a residential construction estimate and find the
errors that cost money? Two simulated Vietnamese house cases with planted
estimating errors, a pre-registered test design, raw answers, and honest
limits — including the model that never finished.

Terminology used throughout: quantity takeoff — bóc khối lượng;
bill of quantities (BOQ) — bảng khối lượng.

## The cases

- [Case 1](cases/case-1.md) — single-storey house, 9 planted errors:
  wrong excavation depth, footing concrete counted twice, wrong
  reinforcement coefficient, large openings not deducted, plaster on one
  face only, paint missing entirely, roof measured as plan area instead
  of sloped area, tile waste forgotten, door count short.
- [Case 2](cases/case-2.md) — two-storey house, 15 planted errors: many
  small leaks plus one heavy steel error, an m²/m³ unit error, a ground
  slab overlapping pile caps, stair components missing piece by piece,
  and a stated total that does not equal the sum of its own lines.

Every dimension, quantity, and price is invented. No real client files,
drawings, or price lists are used.

Answer keys are separate, in [answers/](answers/). If you want to test
yourself or a model, review the cases first and open the answers after.

## Why these errors

The planted errors come from the author's reviewing experience, recorded
in [docs/trade-notes.md](docs/trade-notes.md). The short version:

- Deductions (phần trừ) are the common miss. Small deductions are often
  skipped on purpose — computing them accurately costs more effort than
  the value difference is worth, and the small overage works as waste
  allowance. The cases state this convention explicitly, list the agreed
  non-deductions, and score flagging them as a false alarm. Missing a
  large deduction is a planted error.
- Duplicate quantities concentrate at and below the ground floor
  (sàn trệt trở xuống), where many components intersect.
- Waste is not a fixed rate. The fixed 10% is most common for brick/tile
  because of breakage in transport and installation, so 10% applies to
  tiling only; other quantities are net.
- m² versus m³ is the costliest unit confusion.
- The stair is hard not because people forget it, but because its shape
  forces extra calculation steps across many components: treads, risers,
  waist slab, landing, handrail return.
- Electrical is priced per point (theo điểm), plumbing per system
  (theo hệ).

## The test

Design fixed before running: [docs/test-design.md](docs/test-design.md).
Each model reviews each case 5 times with an identical prompt, answer
keys never in the prompt. Scoring is machine-checked detection and
correction plus a hand check for ambiguous phrasing.

## Results — two models complete, two partial

Full detail: [docs/results.md](docs/results.md). Raw answers, including
failed attempts: [data/raw-results.jsonl](data/raw-results.jsonl).
Scoring script: [data/scoring.py](data/scoring.py).

| Model | Runs | Case 1, 9 errors | Case 2, 15 errors | False alarms |
|---|---:|---:|---:|---:|
| GPT-6.2 Sol | 10/10 | detected 9.0, corrected 9.0 | detected 14.8, corrected 14.8 | 0 |
| DeepSeek V4.1 Flash | 10/10 | detected 8.6, corrected 8.6 | detected 14.4, corrected 13.6 | 0 |
| Gemini 4 Hydrogen | 4/10, supplementary | detected 8.0 mean, range 5–9 | no completed run | 0 |
| Gemini 3.8 Flash | 4/10, supplementary | detected 8.67 mean, 3 runs | detected 13/15, 1 run | 0 |

The supplementary rows are partial data, not a completed third model.
Hydrogen disconnected repeatedly across two days of attempts, including
after a quota reset; the failed attempts are in the raw data. Gemini
3.8 Flash ran below the original intelligence benchmark, at default
reasoning, after the author decided not to wait; its route also
disconnected. Conditions for both are recorded in the results file.

No model flagged an agreed non-deduction or the stair waist slab that
the specification states is already counted: 0 false alarms in every
completed run. The errors that leaked most were the arithmetic total,
the missing paint item, the reinforcement coefficient, and the
stair-opening deduction.

One design flaw found while running: the Case 1 answer-key total priced
the missing paint at a rate never given to participants. Models were
right to refuse to invent it, so Case 1 totals are scored excluding
paint (128,564,400 VND): Sol hit it 5/5, DeepSeek 3/5.

## Limits

- Two simulated cases, invented prices, specification in text rather
  than drawings. Real reviewing also reads drawings.
- The specification is fully written out, so scores sit near the
  ceiling. These cases may be too easy for strong models given a
  complete written spec; a harder version should withhold quantities
  into drawings or tables, or add conflicting revisions.
- Five runs per cell only separates large differences. The Sol–DeepSeek
  gap of about 0.4 errors per case is inside that noise.
- No claim that any model is best at estimating beyond these cases.

## Acknowledgment

The error patterns and test approach are distilled from published
research, open-source projects, and the author's own estimating
practice, rewritten and tested in the author's own system. Credit for
the underlying ideas belongs to their original authors.

## License

MIT. See [LICENSE](LICENSE). Vietnamese version: [README.vi.md](README.vi.md).
