# A Full Prosification of Lean proof of GRH 

**Michael Simkin**<br>
Independent Researcher, Tbilisi, Georgia<br>
[simsim314@gmail.com](mailto:simsim314@gmail.com)

This week-long project presents a mathematical prose exposition of the public Lean 4 proof of the Riemann Hypothesis and the Generalized Riemann Hypothesis for Dirichlet L-functions in [lsernau/grh-lean](https://github.com/lsernau/grh-lean). It follows the readable Lean edition at commit [`72fead102f663d5c7a407964a13dc0cf9d977207`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh). The exposition comprises thirty manuscripts in five tomes, **2,692 bound pages** in total, including a 25-page introductory roadmap at the start of Tome A.

The text follows the formal development's definitions, hypotheses, statements, dependencies, and mathematical arguments closely. It places special emphasis on intermediate steps, motivation, and a pace intended for human readers. AI assisted with drafting and organization. Mathematicians are invited to identify passages that need further explanation or correction.

The argument brings together classical analytic and algebraic number theory, arithmetic geometry, automorphic representation theory, theta lifting, and p-adic methods. It begins with prime-power remainders, constructs arithmetic families and local-to-global comparisons, controls spanning and denominators, and returns through determinant bounds to the analytic zero-exclusion argument. The roadmap explains why each topic enters and how the thirty manuscripts fit together.

## Read the tomes

Start with the roadmap in [Tome A](pdf/Tome_A.pdf), then follow the manuscripts relevant to the part of the argument you want to examine.

| Tome | Contents | Pages |
| --- | --- | ---: |
| [A](pdf/Tome_A.pdf) | Roadmap; analytic and arithmetic foundations | 278 |
| [B](pdf/Tome_B.pdf) | Theta lifts, operators, norms, and local integrality | 892 |
| [C](pdf/Tome_C.pdf) | Quantitative spanning and short forms | 794 |
| [D](pdf/Tome_D.pdf) | Determinants, periods, and arithmetic comparison | 341 |
| [E](pdf/Tome_E.pdf) | Congruences, twisting, and the analytic conclusion | 387 |

The [complete five-tome PDF](pdf/GRH_Complete_v480_rc4.pdf) joins A–E in reading order. Its 2,692 pages retain the printed page numbers of each tome, restarting at 1 for each tome; PDF page labels and bookmarks follow the same organization. The individual PDFs and LaTeX sources are the revised `v480-rc4` edition. [SHA-256 checksums](pdf/SHA256SUMS) identify the six PDF files.

The editable LaTeX is in [`latex/`](latex/). See its [build instructions](latex/BUILD.md). Four inherited PDF annexes supply eight pages for which editable LaTeX was unavailable; they are source inputs for rebuilding, not additional reading volumes.

### From the Lean reading guide to the prose

The upstream [Lean `GUIDE.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md) gives a reading order for the edition followed here. Our [guide-to-prose concordance](LEAN_GUIDE_CONCORDANCE.md) maps that reading order, its topic folders and its terminology to the five volumes. For its final two reduction modules, the shortest route is below (page numbers are those printed in Tome E):

| Lean module | Prose location |
| --- | --- |
| [`src/New/Reduction/MainInequality.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) | [Tome E](pdf/Tome_E.pdf), E5, especially §6, pp. 379–380. The determinant and index bounds combined there are developed in E5, pp. 373–378. |
| [`src/New/Reduction/OneSidedBound.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) | [Tome E](pdf/Tome_E.pdf), E6, §§3–4, pp. 382–385: the real-cutoff estimate and its conversion to half-plane nonvanishing. The final zero statements follow on pp. 385–386. A1 supplies the signed analytic criterion, and A4 supplies the remainder identity used in E6. |

## Provenance and review

The underlying argument is by **Levent Alpöge with Claude**. The shortened Lean development is by **Luke Sernau, colleagues at Anthropic, and Claude**, building on Mathlib. The [public Lean repository](https://github.com/lsernau/grh-lean) reports machine checks of its formal proof; [Andrew Sutherland's verification record](https://math.mit.edu/~drew/shortgrh/) documents additional independent formal checks. Those checks apply to the Lean source. This repository is a prose exposition for mathematical reading and review.

“Full” refers to the thirty-manuscript scope of this exposition. Assigned mathematical inputs retain their stated conditions. Independent review of the prose, its source correspondence, citations, and foundational dependency audit is ongoing.

Please use [Issues](https://github.com/simsim314/GRH-Prose-Sernau/issues) to report a specific mathematical or editorial concern. Include the tome and PDF page, theorem or section, the hypothesis or step in question, and the corresponding Lean location when known. Suggestions for clearer exposition are also welcome. Please direct feedback about this prose edition here, rather than to the upstream repository.

The prose edition is covered by this repository's [MIT license](LICENSE). The upstream attribution and license documents are retained under [`latex/upstream-notices/`](latex/upstream-notices/).
