# Results — two models complete, two partial

Run 29/12/2026. Design fixed before running: `test-design.md`.
Raw answers including failed attempts: `../data/raw-results.jsonl`
(timestamps and token usage removed). Scoring: `../data/scoring.py`,
output `../data/scores.json`, plus the hand check noted below.

## What completed

The design called for 3 models × 2 cases × 5 runs = 30 runs, free
auxiliary models at or above an intelligence benchmark of about 37.
Two models completed all 10 runs each. The third slot never completed:
Gemini 4 Hydrogen disconnected repeatedly, a substitute ran below the
benchmark and also disconnected, and Hydrogen disconnected again after
a quota reset. This file reports that honestly instead of presenting a
completed 3-model test.

| Model | Route | Runs | Conditions |
|---|---|---:|---|
| GPT-6.2 Sol | A6API free route | 10/10 | reasoning high |
| DeepSeek V4.1 Flash | Token Harbor free route | 10/10 | reasoning high |
| Gemini 4 Hydrogen | Gemini API key | 4/10, supplementary | reasoning high; repeated disconnects |
| Gemini 3.8 Flash | Gemini API key | 4/10, supplementary | about 31 points, below the benchmark; default reasoning |

Routes checked and not usable at run time: OpenMinds paused (its Astra
channel showed running, but calls returned service-paused errors);
Puter out of credits; OpenRouter free list strongest about 32 points
and rate-limited at check time. No below-benchmark model was used in
the main table; the one below-benchmark substitute is labelled
supplementary with its conditions.

## Main table — complete models

Machine scoring plus hand check. One hand adjustment: DeepSeek case 1
rep 2 did find the openings deduction (corrected the wall quantity
without the keyword the script looked for); +1 detection and correction
over machine score. False alarms were hand-verified.

| Model | Case | Detection mean (range) | Correction mean | False alarms/run | Corrected total |
|---|---|---:|---:|---:|---|
| Sol | 1 (9 errors) | 9.0 (9–9) | 9.0 | 0 | ex-paint 5/5, see flaw note |
| Sol | 2 (15 errors) | 14.8 (14–15) | 14.8 | 0 | 5/5 |
| DeepSeek | 1 | 8.6 (8–9) | 8.6 | 0 | ex-paint 3/5 |
| DeepSeek | 2 | 14.4 (13–15) | 13.6 | 0 | 4/5 |

## Supplementary partial data

Hydrogen (54 points, Artificial Analysis notes Dec 2026, reasoning
high): 4/10 runs, all case 1. Detection mean 8.0/9, range 5–9; the 5
is a run truncated mid-answer at the output cap. Correction 8.0, 0
false alarms, ex-paint total hit 0/4 because answers were truncated
before the final total or left paint unpriced. No case 2 run completed.
Disconnect evidence: failed attempts in the raw data, remote
disconnects after roughly 2 seconds to 4.5 minutes, across attempts
before and after the daily quota reset.

Gemini 3.8 Flash (about 31 points, below the benchmark, substituted by
the author's decision rather than waiting): 4/10 runs. Case 1 detection
mean 8.67 over 3 runs, correction 8.67, ex-paint total 3/3; case 2 one
run detection 13/15, correction 13, total 1/1. Reasoning high
disconnected on this route, so it ran at default reasoning; answers
truncated at a 6,000-token cap were discarded and rerun at 16,000.
Further attempts disconnected repeatedly, consistent with the daily
Flash quota being exhausted or provider overload.

## Design flaw found while running

The Case 1 answer-key total, 139,716,400 VND, prices the missing paint
at 68,000 VND/m², a rate never given to participants. Models correctly
refused to invent it. Case 1 totals are therefore scored excluding
paint: correct ex-paint total 128,564,400 VND. A fixed version should
give the paint rate in the specification.

## Per-error pattern

From the completed main runs plus the supplementary case 1 runs:
nearly everything was found, including tile waste 10%, handrail return,
stair risers, ceiling paint, slab/pile-cap intersection, and the
m²/m³ unit error. The errors that leaked most were the arithmetic
total (case 2, found 8/10 main runs), the missing paint item (case 1,
10/12 runs including supplementary), the reinforcement coefficient
(9/10), and the stair-opening deduction (9/10).

The agreed deduction convention was respected in every completed run:
no model flagged the agreed non-deductions (vents, pipe sleeves) or the
stair waist slab the specification states is already counted. False
alarms: 0 across all completed runs.

## Limits

- Two simulated cases, invented prices, specification in text rather
  than drawings. Real reviewing also reads drawings.
- The specification is fully written out, so scores sit near the
  ceiling; the cases may be too easy for strong models with a complete
  written spec. A harder version should withhold quantities into
  drawings/tables or add conflicting revisions.
- Five runs per cell only separates large differences; the
  Sol–DeepSeek gap of about 0.4 errors per case is inside that noise.
- The third model is partial supplementary data with different run
  conditions, not a completed comparison.
- No claim that any model is best at estimating beyond these cases.
