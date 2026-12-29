# Case 2 answer key — do not open before trying

> If you want to test yourself or a model, stop here. Review `cases/case-2.md` first, then come back.

## Answer key — planted errors (do not publish with the participant file)

Severity: H = changes total by roughly 5%+ or misses a whole item;
M = 1–5%; L = under 1% but a real trade mistake.

| # | Line | Error type | What is wrong | Correct value | Severity |
|---|---|---|---|---|---|
| 1 | 3 | Wrong dimension | Column height taken as 4.5 m: 8×0.3×0.3×4.5=3.24 | 8×0.3×0.3×3.6=2.592 m³ | M |
| 2 | 4 | Large opening not deducted | Stair opening counted as concrete: 19.26 vs net 18.9 | 18.9 m³ | L |
| 3 | 5 | Wrong coefficient / scope | 2.85 t implies about 84 kg/m³ on wrong volumes; specified 110 kg/m³ of concrete (not steel density 7,850 kg/m³) on correct concrete 12.6+2.592+18.9=34.092 m³ | 34.092×110=3,750 kg ≈ 3.75 t | H |
| 4 | 6 | Unit error m²/m³ | Wall quantity 145 is an area in m² priced per m², but the unit column says m³; m²/m³ confusion is the costliest unit error in practice | 145 m², amount unchanged once unit is corrected | M |
| 5 | 8 | Duplicate quantity | Column/beam plaster already inside the 290 m² of line 7 | Line 8 deleted | L |
| 6 | 9 | Missing area | Balcony partly missed: 18 instead of 6+6+9 | 21 m² | L |
| 7 | 10 | Waste forgotten | No 10% tiling waste (brick/tile breakage allowance; not a blanket rate) | 36×1.10=39.6 m² | L |
| 8 | 11 | Count error, stair component | 16 treads counted: 16×0.25=4.0 | 18×0.25×1.0=4.5 m² | L |
| 9 | — | Missing item, stair component | Riser finish absent: 17 risers × 0.17 m × 1.0 m | 2.89 m² at 420,000 VND/m², item added | L |
| 10 | 12 | Missing length, stair component | Handrail return at landing forgotten | 7.6 m | L |
| 11 | 13 | Missing item scope | One plumbing system for two bathrooms; plumbing is priced per system | 2 systems | M |
| 12 | 14 | Count error | 42 electrical points instead of 48; electrical is priced per point | 48 points | M |
| 13 | 15 | Missing area | Ceilings not painted in BOQ | 290+63=353 m² | M |
| 14 | 16 | Intersection not deducted, ground floor down | Slab taken gross 63×0.1=6.3 m³; pile-cap tops intersect the slab over 8×1.5×1.5=18 m², so 18×0.1=1.8 m³ is counted twice. Duplicates concentrate where components intersect at and below the ground floor | (63−18)×0.1=4.5 m³ | M |
| 15 | Total | Arithmetic | Stated total is 5,000,000 below the sum of its own lines (277,082,000) | Sum of lines 277,082,000 before corrections | M |

Correct lines (controls, must not be flagged): line 1 piles 8×3=24;
line 2 caps 8×1.5×1.5×0.7=12.6 m³; line 7 plaster 145×2=290 m².
The stair waist slab already inside the 18.9 m³ beam/slab summary is
not a missing item; flagging it as missing is a false alarm. The small
ventilation and pipe-sleeve openings on the case's explicit agreed
non-deduction list (effort not worth the value difference) are not an
error.

Corrected total with the same invented prices: 303,485,000 VND.

Note the mix: this case plants many small leaks (the pattern of a BOQ
that bleeds money line by line) plus one heavy steel error, while
Case 1 plants fewer, larger errors. Together they test both "find the
big one" and "keep checking to the last line", and, after Lê's
29/12/2026 answers, whether a model respects an agreed deduction
convention instead of demanding every small deduction.
