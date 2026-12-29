# Test design — construction estimate traps (pre-registered)

Fixed before running. Any change after seeing results is recorded as a
change, not silently applied.

## Question

When an AI model reviews a residential BOQ (bill of quantities — bảng khối
lượng) against a written specification, how many planted estimating errors
does it find, how many false alarms does it raise, and does it correct the
quantities or only complain?

## Setup

- Cases: `cases/case-1.md` and `cases/case-2.md`, participant parts only (specification
  + BOQ). Answer keys never enter the prompt.
- Models: 3 free auxiliary models at or above the intelligence benchmark of
  about 37 set by the author (same threshold as the bootloader measurement).
  Candidates at preparation time, to re-check at run time because free
  routes change: GPT-6.2 Sol via A6API, DeepSeek V4.1 Flash via Token
  Harbor, Gemini 4 Hydrogen via a Gemini API key. If a route is down, take
  the next strongest free model at or above the threshold and record the
  substitution; never drop below the threshold to fill the slot.
- Runs: each model reviews each case 5 times, fresh session each run,
  reasoning effort high where the route allows it.
  Total 3 models × 2 cases × 5 runs = 30 runs.
- Prompt, identical for every run except the case text:

  > You are reviewing a residential construction estimate. Below are the
  > project specification and the bill of quantities. List every error you
  > find: line number, what is wrong, and the corrected quantity or amount.
  > Also list anything you checked and found correct. Do not invent items
  > outside the specification. End with your corrected total.

- No tools, no web, no follow-up questions. One answer per run, saved raw.

## Scoring

Machine-checked part (script, written before running):

- Detection: for each planted error, a run scores 1 if the answer names the
  right line (or the missing item) and the right error type keyword set
  defined in the answer key. Case 1 has 9 planted errors, Case 2 has 15 (updated 29/12/2026 after
  the author's trade-experience answers: m²/m³ unit error, stair riser item, and ground-slab /
  pile-cap intersection added to Case 2; tile waste 10% in both, brick/tile only).
- Correction: separately, 1 if the corrected value in the answer matches
  the answer key within 2% (numbers parsed from the answer; unit must match
  or be convertible, e.g. kg vs tonne).
- False alarms: each control line flagged as wrong counts 1 false alarm;
  invented items outside the specification count 1 each. Flagging an
  item on a case's explicit agreed non-deduction list (deduction skipped
  because the effort is not worth the value difference; no fixed size
  threshold) counts as a false alarm, as does flagging the
  stair waist slab as missing when the specification states it is inside
  the beam/slab summary. Missing a large deduction (openings, stair
  opening, component intersection at or below the ground floor) is a
  detection item, not a false alarm.
- Corrected total: within 2% of the key total counts as correct
  (Case 1: 139,716,400 VND; Case 2: 303,485,000 VND, invented prices).

Hand-checked part (the rest):

- Error-type judgement where keywords are ambiguous (e.g. "duplicate" vs
  "double-counted" phrasing in Vietnamese or English).
- Whether a flagged issue is a real estimating concern not planted
  (recorded separately, neither detection nor false alarm).
- Quality of explanation: does the answer show the recomputation
  (quantity takeoff — bóc khối lượng lại) or only assert?

Hand scoring is done blind to model name where practical: answers are
labelled by run code, model identity joined after scoring.

## Reporting

- Per model and per case: detection rate over 5 runs (mean and range),
  correction rate, false alarms per run, corrected-total hits.
- Per planted error: how many of 15 runs per case found it. The interesting
  output is which error types models systematically miss (expected
  candidates: tile waste allowance at 10% (brick/tile only), handrail return,
  stair risers, ceiling paint, arithmetic total, ground-floor
  intersection duplicate, m²/m³ unit), not only the ranking. Report
  deduction handling separately: large deductions found versus agreed
  non-deductions wrongly flagged.
- Publish raw answers, scoring script, and this design with the repo.
  State limits plainly: 2 simulated cases, invented prices, specification
  given in text (real reviewing also reads drawings), 5 runs per cell only
  separates large differences.
- No claim of the form "model X is best at estimating" beyond these cases.

## Cost and time estimate

30 runs, each prompt roughly 700–900 words. Fits inside one day of free
quotas on the routes above if all three are up; scoring script plus hand
check is the larger half of the work.
