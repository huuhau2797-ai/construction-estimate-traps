# Case 1 answer key — do not open before trying

> If you want to test yourself or a model, stop here. Review `cases/case-1.md` first, then come back.

## Answer key — planted errors (do not publish with the participant file)

Severity: H = changes total by roughly 5%+ or misses a whole item;
M = 1–5%; L = under 1% but a real trade mistake.

| # | Line | Error type | What is wrong | Correct value | Severity |
|---|---|---|---|---|---|
| 1 | 1 | Wrong dimension | Depth taken as 0.7 m instead of 0.9 m: 34×0.8×0.7=19.04 | 34×0.8×0.9=24.48 m³ | M |
| 2 | 4 | Duplicate quantity, below ground floor | Same footing concrete counted twice under a second name; duplicates concentrate where components intersect at and below the ground floor | Line 4 deleted; footing concrete is 8.16 m³ once | H |
| 3 | 5 | Wrong coefficient | 68 kg/m³ used instead of the specified 85 kg/m³ of concrete (not steel density 7,850 kg/m³) | 8.16×85=693.6 kg | M |
| 4 | 6 | Large openings not deducted | Gross area used: 96×0.1=9.6 m³; the 14 m² of large openings must come out | (96−14)×0.1=8.2 m³ | M |
| 5 | 7 | One face only | Plaster counted on one face of net wall | 82×2=164 m² | M |
| 6 | — | Missing item | Paint on plastered area absent from BOQ | 164 m² paint, item added | H |
| 7 | 8 | Plan area instead of sloped area | 5×12=60 m² plan area used | 6×13=78 m² actual sheet | H |
| 8 | 9 | Waste forgotten | No 10% tile waste (brick/tile breakage allowance; not a blanket rate) | 60×1.10=66 m² | L |
| 9 | 10 | Count error | 4 door sets instead of 5 | 5 sets | M |

Correct lines (controls, must not be flagged): line 2 lean concrete
34×0.8×0.1=2.72 m³; line 3 footing concrete 34×0.6×0.4=8.16 m³;
line 11 electrical points 18, priced per point. The two vents not being
deducted is on the case's explicit agreed non-deduction list (effort not
worth the value difference), not an error: flagging it
counts as a false alarm (over-precision), while missing the 14 m² large
opening deduction on line 6 is error 4 above. Stated total equals the
sum of the wrong lines, so there is no arithmetic trap in this case.

Corrected total with the same invented prices, paint at 68,000 VND/m²:
139,716,400 VND. The planted BOQ understates the job despite the
duplicate line, because the missing paint, roof area, and steel
outweigh it.
