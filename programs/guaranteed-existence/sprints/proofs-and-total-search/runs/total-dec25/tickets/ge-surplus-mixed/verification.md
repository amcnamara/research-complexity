# Mixed functionality · handback

[Product rule](product.md) · [Threshold](threshold.md) · [Promised inputs](promise.md) · [Functional estimate](moderate.md) · [Sharper transfer](price.md) · [Register](../../../../../../OBLIGATIONS.md)

## Decision

Use $`2n`$ rows and $n$ holes. All empty rows and same-hole collisions are sources. Within-row pairs are sources except in $k$ specified rows. The minimum $`T(n,k)`$ charges the absolute real coefficients of an exact identity on all inputs, with arbitrary positive and negative literal refinements. The same list of terms must work on the entire domain.

**Main candidate.** Equation (4) gives $`\log T(n,k)=\Theta(\log n+k^2/n)`$ uniformly. At $`k=\lfloor n/2\rfloor`$ the cost is exponential. Polynomial mass is possible exactly for $`k=O(\sqrt{n\log n})`$. This interpolates between using only the functional part when $k$ is small and fixing the functional rows to private holes when $`k\gt n`$. That private-hole restriction leaves a plain board with $k$ rows and $`k-n`$ holes and gives the plain lower bound when $`k-n\ge2`$. It cannot by itself reach the requested interior case.

The new restriction allocates **two inconsistent blocks**. The $K$ plain rows get $`2\lfloor K/5\rfloor`$ holes, where $`K=\min(k,\lfloor n/2\rfloor)`$. For $`K\ge5`$ this leaves enough room for the two-hole signed table and still puts the other block below twice its number of holes by at least $`K/5`$. Ordinary cube maximization makes the two tests compatible even if a refinement restricts both blocks. The lower construction, including the calibration table and row-deletion proof, is given in full. The threshold proof uses the classical plain upper bound for large $k$ and does not depend on the earlier surplus candidates or the preprint's all-ratios theorem.

| Additional conclusion | Inputs and review scope |
|---|---|
| At most one plain double costs $`O(n^{5/2}+kn^2)`$ even with arbitrary functional rows. A fixed number of exceptional plain rows of arbitrary sizes also costs polynomial mass. | Exact constructions in (11)–(12) and the last section of [the promise argument](promise.md). |
| On maps plus one double the order is $`\Theta(n^{5/2}+kn^2)`$. | Lower bound uses [cube (8)](../ge-surplus-cube/cube.md) and [cube (15)](../ge-surplus-cube/sources.md), pending review. When the plain rows each have at most two marks and $`k^2/n\gg\log n`$, reaching the full exponential scale requires allowing $`\Omega(k^2/n)`$ doubles by (12) independently of those inputs. |
| Ignoring the plain rows is asymptotically optimal for $`k=o(n^{3/5})`$, giving polynomial exponent $`5/2+c/4+o(1)`$ when $`k^2\sim c n\log n`$ for fixed $`c\gt0`$. | Equations (13)–(18) use the earlier signed construction, new growing-deficit estimates and Tripodo Theorem 3. These are separate review targets. |
| For $`\sqrt{n\log n}\ll k\ll n`$, $`\log T(n,k)\sim k^2/(4n)`$. | Only the preprint's plain lower bound is needed beyond the estimates included with (4), the allocation in (17) and the binomial asymptotics. |

**Next decision.** First attempt a fresh independent challenge to (4), including products with literals in both blocks and the calibration of the two-hole table. Assess (13)–(16) separately with the signed parent available only after the review freeze. The factors $L$ multiplying the error terms in the moderate range matter there. A distinct question is the least number of simultaneous doubles permitting $`\exp(\Omega(k^2/n))`$ cost on the two-mark domain when $`\sqrt{n\log n}\ll k\ll n`$. The restriction giving (9) uses up to $`\lfloor K/5\rfloor`$ doubles. Equation (12) gives a necessary count, leaving a gap for sublinear $k$. No claim of a polynomial term count, integer simulation, ordinary search bound or sharp linear-regime exponent is made.

## Comparisons and attribution

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), published 2 July 2024, Definitions 5–9, Proposition 12, Definition 13, Theorem 2 and [§4 question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13). The source model uses the same pointwise twin-literal cost. We vary which rows have functionality sources.
* [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1), 27 November 2026, Lemmas 8–10 and 15, Proposition 14 and Corollary 16 give the row-deletion method, a six-label three-hole table, the functional construction and its polynomial transition. The two-hole four-label table here caps every plain row at two marks. The [preprint](https://hexagonmath.org/2611.01187v1) reports a formal companion, which this investigation has not audited. We use Theorem 3 as an external preprint input only in [the sharper transfer](price.md).
* The original [surplus cube argument](../ge-surplus-cube/verification.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402` is pending independent review. Its subset bound for the omitted $k$ rows gives $`\Omega(kn^2)`$ even on the smaller promise. It cannot yield superpolynomial growth from those inputs alone. The matrix comparisons in (13)–(14) use the parent's [applications](../ge-surplus-cube/boxes.md) of [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1) and [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7).
* **Receiving decision.** The prior prediction at $`n^2`$ rows was that a direct functional lift by ordinary row selection and substitution would be expensive. [The selector obstructions](../ge-synth-plain/pullback.md) at `cdf53b7ad9bd4be38148795985f5fa12366855f5` support that prediction for two explicit charges, namely a combined empty-row contribution with limited dependence and separately expanded terms for fair row-local selectors. They allow escape by cancellation across terms and do not resolve the unrestricted plain question. They left this mixed test unchanged. The new argument uses no selector assumption. Its random split is an exact expansion of a row excess on a promise.
* Starting revision `c5632c8b4a998f2baa5162ee3fe8c7cadcdaa779`. Searches used the program, semantic and academic indexes for mixed and partial functionality, signed row-deletion tests, disjoint products and total coefficient size. S2AG CS is dated 10 November 2026, Crossref links July 2026 and arXiv metadata through 25 December. Checks in both citation directions under arXiv 2205.03577 found the proceedings-related literature and one indexed citing record on unary Sherali–Adams. The ICALP DOI resolved in title search but lacked an S2AG citation identifier. Online searches revisited the principal statements and looked for later work on mixed functionality. Recent Hexagon coverage is incomplete. Priority remains open.

## Replay and checks

Run from the repository root, using the Lean 4.19.0 pin and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-mixed
python3 -B "$d/blocks.py"
python3 -B "$d/promise.py"
python3 -B "$d/prices.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Mixed.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Finite signed tests](blocks.py) check all $`441`$ two-hole box pairs, average over actual label injections, extend by copying atom weights by pattern and sum on all ordinary traces. On a $`10`$ by $`5`$ board with five plain rows the following two components can be combined. The ordinary peaks equal the objectives in these finite examples. The general proof does not assume this.

| Rows and holes | Kind | Ordinary traces | Traces forcing an empty row | Mass | Normalized empty peak |
|---|---|---|---|---|---|
| 5 and 2 | Plain | 1444 | 1179 | $`7/2`$ | $`2/7`$ |
| 5 and 3 | Functional | 54872 | 32143 | $`13/2`$ | $`2/13`$ |

The product maximum follows by factorization over $`79\,235\,168`$ pairs of traces. They were not looped over individually. Contradictions and all other source types vanish by support. The program also verifies the price estimate in (6) through $`K=160`$ and the functional integral formula and deficit comparisons through $`n=100`$.

[Promise checks](promise.py) verify the literal split and the cleared polynomial for unrestricted mark counts on all individual rows through $`n=6`$. For each $k$ at $`n=2,3`$, sort plain rows and functional rows separately. The aggregate excess and the integrated coefficients are invariant under these permutations. The test evaluates the expansion through the actual number of plain doubles and checks the first-level error $`e(e-1)/((n+z)(n+z+1))`$. Across the two sizes there are $`39\,090`$ representative multisets and $`228\,202`$ boards with the designated cut and exactly two plain doubles, all of which defeat the first correction.

[Price checks](prices.py) compare (18) with direct rational beta sums in $`7770`$ cases. The remaining output is floating point diagnostic evidence. For $`k=\lfloor\sqrt{n\log n}\rfloor`$ the price error is $`\log C(2n-k,n)`$ minus the log asymptotic price for $C$ from (15). The removal column is the log of (18) with $`B=1`$ to illustrate convergence only. No claim that this finite choice satisfies the plain lower comparison is intended.

For a different stress test take deficit $`b=\lfloor n^{2/3}\rfloor`$, fixed cutoff width six and $s$ the nearest integer to $`b/2+\sqrt{n/2}`$. All outside rows deny the same $s$ holes. Use the [parent routines](../ge-surplus-cube/window.py) at the pinned revision above. The last two columns give the extra map contribution and the residual after the opposite-pair correction in units of $`\beta`$, taking the larger absolute value over the pin allowed and denied. The Simpson grids with $`256`$ and $`512`$ subintervals agreed within $`2\cdot10^{-10}`$ in these runs.

| Holes | Price error | Removal | Deficit | Extra map contribution | Residual |
|---|---|---|---|---|---|
| 4096 | 0.014940 | −2.020684 | 256 | 1.033051 | 0.074249 |
| 65536 | 0.008564 | −1.563104 | 1625 | 1.414727 | 0.038218 |
| 1048576 | 0.003613 | −1.096441 | 10321 | 2.052576 | 0.021226 |
| 16777216 | 0.001329 | −0.712415 | 65536 | 3.088745 | 0.012413 |

These samples show the significance of retaining the factor $L$ twice in (14)'s application. The uniform estimates for arbitrary row restrictions are hand arguments.

[Lean](Mixed.lean) proves `normalize` for finite families closed under the stated intersections, including preservation of support, and `combine` for products of normalized tests. Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The translation of board tests to the hypotheses, the calibrated table and lift, the bounds on integrals, asymptotics, appeal to finite linear programming duality and the complete identities remain outside this file.

Intermediate checkpoints are `71549797299f82fcb1c4d8edacf20448b14f4d71` for the threshold, `b8a95c40cf31e94148b53d9b737a19f5ca36c89d` for promises and `57d33063de25160f205c5f1631d750cdf45b6f24` for the sharper comparison.
