# Lean reading guide → five-volume prose concordance

This is a navigation aid for readers of the upstream [Lean reading guide](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md). The prose follows the readable `grh/` edition of `lsernau/grh-lean` at [commit `72fead102f663d5c7a407964a13dc0cf9d977207`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh). The Lean paths below are relative to that edition's `src/` directory.

Page numbers are **bound pages within the named tome**, not page numbers in the complete PDF. Each tome has its own numbering. The [A0 roadmap](pdf/Tome_A.pdf) occupies Tome A, pp. 1–25, and its final table gives the bound-page range of every manuscript. The links below lead to the PDFs; use the cited pages and manuscript headings there. A correspondence points to the relevant mathematical discussion, not necessarily a line-by-line rendering of a Lean file or an independent verification of its inputs.

## 1. Follow the guide's suggested reading order

The upstream guide's [“Where to start”](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#1-where-to-start) names these files and conclusions in order.

| Lean reading step | Where to read the prose |
| --- | --- |
| `Statements.lean`, `Main.lean`, and the five final statements | [Tome E](pdf/Tome_E.pdf), E6, pp. 381–387, especially §6 on p. 386; the argument's overview is [Tome A](pdf/Tome_A.pdf), A0, pp. 1–25. The Lean axiom audit belongs to the formal development, not to the prose. |
| `New/Reduction/Data/FieldsAndPlaces` | [Tome A](pdf/Tome_A.pdf), A2, pp. 45–81 (CM field, places, characters and Weil data); A4, pp. 144–189 (parameters and admissible data). |
| `New/Reduction/Data/AdmissibleData`, `LevelAndTwists`, `Sizes` | [Tome A](pdf/Tome_A.pdf), A4, pp. 144–189, especially the exact arithmetic interface, simultaneous existence, scales, ranks, levels, twists and remainder identity; A2, pp. 45–81, supplies the field arithmetic. |
| `New/Reduction/Lattices/Heights`, `TwistedLattice` | [Tome A](pdf/Tome_A.pdf), A6, pp. 265–278 (family heights, twisted lattices, index, covolume and product formula); their final comparison is in [Tome E](pdf/Tome_E.pdf), E5, pp. 373–380. |
| `New/Reduction/PrimeSums` | [Tome A](pdf/Tome_A.pdf), A1, pp. 26–44 (smoothed prime remainder and signed zero criterion), and A4, pp. 144–189 (weighted prime sums, main amount and exact remainder identity). |
| `New/Reduction/IntegralTargetForms` | [Tome C](pdf/Tome_C.pdf), C6, pp. 774–794, beginning with the integral target twisted lattice on p. 775; see also [Tome B](pdf/Tome_B.pdf), B5–B6, pp. 616–892, for the composite's integral construction. |
| `New/Reduction/ShortAndEnough`: Theorems A and B | [Tome C](pdf/Tome_C.pdf), C6, pp. 774–794. The short-form inputs are developed in [Tome B](pdf/Tome_B.pdf), B4–B6, pp. 488–892; the spanning estimates in [Tome C](pdf/Tome_C.pdf), C1–C5, pp. 2–773. |
| `New/Determinant/Twist/LongForms`: Theorem C | [Tome E](pdf/Tome_E.pdf), E5, pp. 373–380. Its determinant, period, single-lift and denominator inputs are developed in [Tome B](pdf/Tome_B.pdf), B2–B3, pp. 144–487; [Tome D](pdf/Tome_D.pdf), D1–D6, pp. 2–341; and [Tome E](pdf/Tome_E.pdf), E1–E4, pp. 2–372. |
| [`New/Reduction/MainInequality`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean): `star_inequality` | [Tome E](pdf/Tome_E.pdf), E5 §6, pp. 379–380. E5, pp. 373–378, sets up the determinant and index bounds that are compared there. |
| [`New/Reduction/OneSidedBound`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean): one-sided estimate and `grh` | [Tome E](pdf/Tome_E.pdf), E6 §§3–4, pp. 382–385 (real cutoffs and half-plane nonvanishing), followed by the final zero statements on pp. 385–386. Its signed analytic criterion is in [Tome A](pdf/Tome_A.pdf), A1, pp. 26–44; its data and remainder identity are in A4, pp. 144–189. |

## 2. Find the guide's objects and topic folders

The guide's first section also names the principal object files. `New/UpperBound/Objects/LabelsAndIndexTypes`, `Rows`, `Columns`, `RowChain` and `PoincareMap` are read alongside [Tome B](pdf/Tome_B.pdf), B1, pp. 2–143 (spaces, labels, source forms and row lifts), then B5, pp. 616–739 (the seesaw and composite). `New/UpperBound/Size/ShortColumns` leads to B4–B6, pp. 488–892, and the short-form endpoint C6, pp. 774–794. `New/Determinant/Chain/NormOfChain` is treated in B3, pp. 212–487. `New/Determinant/Twist/FitTwists` leads to [Tome E](pdf/Tome_E.pdf), E3–E4, pp. 257–372, especially the simultaneous regular family in E4.

The guide's folder table has this volume-level correspondence. A folder can supply inputs to several manuscripts, so these rows overlap.

| Guide topic / Lean folder | Prose route |
| --- | --- |
| The theorem and reduction — `New/Reduction` | [Tome A](pdf/Tome_A.pdf), A1–A2, pp. 26–81; A4, pp. 144–189; A6, pp. 265–278; [Tome C](pdf/Tome_C.pdf), C6, pp. 774–794; [Tome E](pdf/Tome_E.pdf), E5–E6, pp. 373–387. |
| Theta derivatives — `New/Derivatives` | [Tome A](pdf/Tome_A.pdf), A2–A5, pp. 45–264 (field, vacuum, formal groups and derivative divisibility); [Tome B](pdf/Tome_B.pdf), B4, pp. 488–615 (sharp bounds and costs). |
| Composite-lift upper bound — `New/UpperBound` | [Tome B](pdf/Tome_B.pdf), B1, pp. 2–143, and B4–B6, pp. 488–892; [Tome C](pdf/Tome_C.pdf), C6, pp. 774–794, closes the shortness and index estimates. |
| Second-moment spanning — `New/Spanning` | [Tome B](pdf/Tome_B.pdf), B2, pp. 144–211 (equal multiplicities); [Tome C](pdf/Tome_C.pdf), C1–C6, pp. 2–794 (Bessel estimates, unfolding, off-main and main terms, spread and Theorem B). |
| Determinant lower bound — `New/Determinant` | [Tome B](pdf/Tome_B.pdf), B2–B3, pp. 144–487; [Tome D](pdf/Tome_D.pdf), D1–D5, pp. 2–301; [Tome E](pdf/Tome_E.pdf), E4–E5, pp. 361–380. |
| One-lift lower bound — `New/OneLift` | [Tome D](pdf/Tome_D.pdf), D1–D5, pp. 2–301 (periods, false lifts, Hecke values, comparison operator and single-lift height). |
| Congruences and denominators — `New/Congruences` | [Tome D](pdf/Tome_D.pdf), D6, pp. 302–341 (attached representations and main summands); [Tome E](pdf/Tome_E.pdf), E1–E4, pp. 2–372 (local defects, first-order congruences, Selmer twists and regular families). |
| Large-gap discrete series supplement — `New/Appendix` | [Tome C](pdf/Tome_C.pdf), C1, pp. 2–233. |

The guide's `Lib` paragraph lists background theories used across the argument rather than a single proof stage. For orientation: field and CM constructions are in A2–A3; analytic prime estimates in A1 and A4; theta and period formulas across B2–B3 and D1–D4; cohomological and Galois inputs in D6 and E1–E3. Consult the named Lean source and its references for the exact statement of any background theorem.

## 3. Use the guide's glossary, sizes and conventions

| Guide section | Prose entry point |
| --- | --- |
| [§2 Glossary](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#2-glossary): places, fields, weights, scales, prime sums and remainders | [Tome A](pdf/Tome_A.pdf), A0, pp. 1–25; A1–A2, pp. 26–81; A4, pp. 144–189. |
| Glossary: jets, vacua, source and target forms, lifts, labels, seesaw and composite | [Tome A](pdf/Tome_A.pdf), A3 and A5, pp. 82–143 and 190–264; [Tome B](pdf/Tome_B.pdf), B1–B6, pp. 2–892. |
| Glossary: heights, twisted lattices, index, covolume, determinants and auxiliary forms | [Tome A](pdf/Tome_A.pdf), A6, pp. 265–278; [Tome B](pdf/Tome_B.pdf), B3, pp. 212–487; [Tome D](pdf/Tome_D.pdf), D3–D5, pp. 137–301; [Tome E](pdf/Tome_E.pdf), E5, pp. 373–380. |
| Glossary: filling, floors, cuts and Bessel estimates | [Tome C](pdf/Tome_C.pdf), C1–C6, pp. 2–794. |
| Glossary: false lifts, exchanges, Selmer conditions, denominators and regular families | [Tome D](pdf/Tome_D.pdf), D1–D6, pp. 2–341; [Tome E](pdf/Tome_E.pdf), E1–E4, pp. 2–372. |
| [§3 Sizes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#3-sizes) | [Tome A](pdf/Tome_A.pdf), A4, pp. 144–189, develops the parameter and scale hierarchy; [Tome E](pdf/Tome_E.pdf), E5–E6, pp. 373–387, uses it in the final bounds. |
| [§4 Conventions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#4-conventions) and [§5 Global settings](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#5-global-settings) | These explain Lean names, implicit instances, coercions and elaboration settings. They are source-reading instructions; use the upstream guide itself when checking a formal statement. The prose uses mathematical terminology and gives its own local notation at the start of each manuscript. |

For a short mathematical first pass through the collection, see A0, “How to read the five tomes without losing the thread,” [Tome A](pdf/Tome_A.pdf), pp. 19–21. It gives a selected-page route and three deeper routes for Theorems A, B and C.
