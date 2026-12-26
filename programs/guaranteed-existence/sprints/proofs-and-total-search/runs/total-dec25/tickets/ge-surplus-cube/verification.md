# Surplus on the Boolean cube · handback

[Cost correction](price.md) · [Sharp ratio](cube.md) · [Uniform estimates](boxes.md) · [Charges by source](sources.md) · [Register](../../../../../../OBLIGATIONS.md)

**Decision for review.** A bounded-cost exact lift has an intrinsic loss. For $`m=2n+O(\sqrt n)`$ the functional optimum is asymptotic to $`3/2`$ times the map optimum. At $`m=2n`$ the leading constants at scale $`n^{5/2}`$ are $`\sqrt\pi`$ on maps and $`3\sqrt\pi/2`$ on the full functional cube. The separation already holds on adding boards with one double row and all other rows single and avoiding its two holes. The proof uses one signed measure against **all** refinements of all source types.

There is a further constraint on any lift. For every proof with $`O(C)`$ collision charge, the total shortfall of the individual within-row charges from $`C/(2J)`$ is $`o(C)`$, where $J$ is the number of within-row pairs. Near the optimum the sum of absolute deviations is $`o(C)`$. Omitting any fixed positive fraction forces $`\Omega(\sqrt n\, C)`$ collision charge, even allowing unlimited empty-row and remaining within-row terms. For this last claim the measure may depend on the subset under test, then works against all columns at once.

**Correction to the parent.** Start revision `b65731d94fc7d46ee8712101febb926749d404d2`. At `6c9d3e0b911e08837d0b3c859dd98504831aac74` the [parent price (13)](../ge-surplus-transition/maps.md) is valid. Its simplification in (12) omitted a factor $`m/n`$, affecting the functional upper comparison stated there and in [the handback](../ge-surplus-transition/verification.md). Equation (2) of this ticket corrects it throughout the stated range. The $`5/4`$ target itself is ruled out at $`m=2n`$ by (8). Only this ticket's files changed. The map proof is also given here for the window. The new argument does not require the parent tight-projection result.

## Reference points and coverage

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), 2 July 2024, Definitions 5–9, Proposition 12 and Definition 13 give the coefficient model. [Section 4, question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) asks how surplus and functionality affect it. The map restriction used here is a distinct comparison domain for that question.
* [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1#page=6), deposited 27 November 2026, Proposition 14 gives the full functional construction and Lemma 15 the matching-supported lower bound. Corollary 16 gives the polynomial transition and the order above two by any fixed ratio. We discard incompatible terms of that construction, compute the cost exactly before merging and prove its optimality to leading order in the central window. The [preprint record](https://hexagonmath.org/2611.01187v1) reports a Lean companion. We have not independently audited it. The Hexagon number is distinct from the unrelated arXiv identifier with the same digits.
* We use [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1), 4 August 2005, and [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7), version 2, [journal record](https://doi.org/10.1080/03081087.2024.2436061). The [paired-column application](../ge-surplus-flexible/permanents.md) follows also from the [finite subset inequality](../ge-surplus-range/rate.md). The new step is the zero-mass signed change on one row linked to the smaller board with both holes deleted. Equations (5)–(6) compare all refinements of the two sizes, and (16)–(17) balance the surviving singleton contributions for arbitrary subsets.
* Local program, semantic and academic searches used functional pigeonhole, surplus, total coefficient size, row charges and signed witnesses. The partial snapshot reports S2AG CS on 10 November 2026, July 2026 Crossref links and arXiv metadata through 25 December. The reference and citation check for arXiv 2205.03577 returned 27 S2AG references and one citing record on unary Sherali–Adams. The proceedings DOI did not resolve for citation lookup in that shard. A broad text query exceeded the local database spill limit. A narrower title query recovered the preprint and proceedings records. The external search and direct primary statements above supplement these indexes. Citation coverage of the recent Hexagon deposit is incomplete. Priority remains open.

## Review scope

Equations (8) and (15) are candidates for separate independent checks. To challenge (8), test the smaller-board collision calculation with positive literals that admit a double but no singleton, the sign of (6), and the factor $`\gamma`$ in (11). For (15) the wrong quantifier would be to test a fixed selection of sources before the proof is known. Check a selection depending on both the row and the unordered pair, including the error for a single exceptional row in (21). A review of the earlier map theorem cannot validate these steps.

The only approximation is in estimating costs as $n$ grows. The identities and signed tests are exact. No plain-model transfer, tight marginal constraint, integer upper bound or claim outside the stated window follows. The written derivations require independent review, especially the uniform permanent estimates and the propagation of (19) through the smaller minors. A separate next question is whether the loss from forbidding a positive density of within-row sources can be achieved with $`O(\sqrt n\, C)`$ for a specified nontrivial family. Equation (15) supplies only a lower bound there.

## Reproduction

Use Lean 4.19.0 from the repository pin and compiled Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the repository root.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cube
python3 -B "$d/price.py"
python3 -B "$d/exact.py"
python3 -B "$d/split.py"
python3 -B "$d/window.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Cube.lean" &&
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Split.lean"
)
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Upper tests](price.py) form every term, evaluate the identity on all boards at $`(n,m)=(2,4),(3,4),(3,5)`$, a total of $`37\,120`$ boards, and separately verify the prices for $`2\le n\le50`$ and $`n\lt m\le3n`$. These include simultaneous empty and multiple rows.

[Exact lower tests](exact.py) use rational arithmetic with $`g(u)=35(1-u^2)^3/32`$ on $`[-1,1]`$ and zero elsewhere. Test constants $`a=2/3`$, $`\gamma=1/17`$ and slope $`1/9`$ make the polynomial identities rational and exercise the signs. This tests (9)–(11) without assuming any limiting bound. One calculation uses occupancy coefficients and moves density derivatives to powers. The other uses permanents and exact Lagrange integration through degree $`m+6`$. The former builds the entire measure before evaluating any column.

| Holes | Rows | Boards in support list | Within-row cases | Collision cases | Nonzero collision perturbations |
|---|---|---|---|---|---|
| 3 | 5 | 258 | 5 | 286 | 66 |
| 3 | 6 | 747 | 6 | 1001 | 130 |
| 3 | 7 | 2208 | 7 | 3003 | 225 |
| 4 | 6 | 5248 | 56 | 31465 | 15234 |

Symmetry fixes a source. Empty rows vanish. On a within-row test the other rows are arbitrary restricted singletons avoiding both holes. On a collision the two pinned rows must be singletons. Enumerate the three possibilities per additional bit, collapse row tests only when they agree on the possible singleton and double states, and sort outside rows. The counts include identically impossible traces. Contradictory literals give zero.

[Weighted tests](split.py) verify (17) for all selections and all cuts with two through five holes, $`33\,864`$ tests. For $`n=4,m=6`$ they build the perturbation on a fixed row for each of the six individual source selectors, evaluate all special row traces and ordinary outside sets up to permutation of the other rows, and compare with the weighted version of the perturbation in (11). This gives $`137\,088`$ tests. The calculation fixes the collision label and varies the selector, including pairs containing that label. The general selection is linear in these selectors.

[Gaussian diagnostics](window.py) use floating point Simpson integration with $`256`$ and $`512`$ subintervals. For $`m=2n`$, $k$ the nearest integer to $`\sqrt{n/2}`$ and a **fixed** cutoff width six, the following are in units of $`\beta`$ except total mass. The final three columns use common outside sets denying $k$ holes and take the larger modulus over the pin allowed or denied. The tilt column is the extra map contribution alone. The residual includes the signed row change. The last column uses (15)'s measure, selecting in each row the clique on $`\lfloor n/2\rfloor`$ allowed holes away from the pin. No selected pair then crosses the cut, so singleton payments on unselected pairs are essential.

| Holes | Total mass | Within-row test | Bare collision | Tilt | Residual | Clique residual |
|---|---|---|---|---|---|---|
| 1024 | 0.754400 | 0.485251 | 0.499828 | 0.280421 | 0.016543 | 0.002764 |
| 16384 | 0.751097 | 0.497002 | 0.499989 | 0.257995 | 0.003890 | 0.000626 |
| 262144 | 0.750270 | 0.499297 | 0.499999 | 0.251244 | 0.000953 | 0.000152 |

The script also uses the slowly growing cutoff from (8) and the two window offsets $`\pm\sqrt n`$ at width six. At $`n=262144`$ the growing cutoff is only about $`1.589`$ and total mass is $`0.618847`$ against the corresponding cutoff approximation $`0.618574`$. Neither a few masks nor quadrature differences certify a uniform peak.

[Integral lemmas](Cube.lean) prove (14) with its finite derivative discrepancy retained, the mass cancellation for tails satisfying the displayed differential equation with boundary assumptions, and the scalar simplification in (2). [Finite sums](Split.lean) prove the pair and outgoing identities and (17) for symmetric weights, with internal weight expressed as half the directed sum. For the application the diagonal is zero. Each reported `#print axioms` uses only `propext`, `Classical.choice` and `Quot.sound`. These lemmas do not mechanize polarization, distribution limits, supporting norm inequalities, estimates on all masks or the complete lower and upper proofs.

The correction was published at `f7e51238e031ba7d45d4674d530a3f20ce9f3d46`, the sharp comparison at `d2aea1afe41e4a8d0a111b896fda37d87f89e605` and the arbitrary subset result at `3803d2bb533df417224ea7e0bd94507d5d5bb0bb`.
