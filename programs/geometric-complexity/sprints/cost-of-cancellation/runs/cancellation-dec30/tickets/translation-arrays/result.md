# Even the cheapest common factors need many translation patterns

WILD · [Recourse](../../../../../../OBLIGATIONS.md) and [slack](../../../../../../OBLIGATIONS.md) · Candidate, author evidence

**Decision.** Drop the proposed polynomial bound on each factor's support patterns in the repeated-tuple test. A box reading only left totals defeats it even after minimizing over common factorizations and choosing one preimage per sum. For the weaker average question the remaining width problem is equivalent, within an additive quadratic term, to [the centered system (16)](center.md). The gain over $`D\log D`$ remains open.

## What is minimized

There is one split with $t,p,q$ proportional to $n=t+p+q$ and $D=n(n+1)/2$. Use every binary tuple $A$ and every sign matrix at fixed contrast $`0\lt\delta\lt1`$, with the common selector penalty in [(1)](transfer.md). A designer may choose an arbitrary polytope $Q$ with one point per tuple maximizing throughout its sign cube. All words plus **every** point of $Q$ are columns. Common nonnegative row factors are fixed against that whole set. A column vector may depend on the visible sum and must be shared across all prices. Ties are exact. There is no randomness, approximation, bit restriction or constraint on the dimension of lifted fibers.

For each coordinate $`\ell`$, $`M_\ell`$ counts the arrays from [contrast (20)](../dense-mixtures/contrast.md) at `25079de5effcb086fa39e8cff71314ca447e56bd`. Each array reads at each selector and left subset whether any right word omitting one label has positive column value at the selected translate.

## Findings

1. [The box proof (9)–(15)](box.md) gives common width $`O(n^{\log_2 7}\log n)`$ with $2tp$ negative inequalities. The box is precisely the second segment family in the contrast test with a polynomial dilation. It has a unique optimizer per tuple uniformly over even the closed weight box. Disagreements of tuple bits pay for changes of Boolean intermediate values. A local nonnegative table per gate makes those payments telescope across shared wires. The computation certifies a fixed slack table. It makes no claim of a scalar circuit for the unrestricted support function.

2. Consequently the imported (20) forces the following at **every** minimum, for every admissible simultaneous optimizer choice and every section, both for this particular box and when optimizing over redesigns under the premise.

```math
 \frac1r\sum_{\ell=1}^r\ln M_\ell
     =\Omega\!\left(\frac{n^{3-\log_2 7}}{\log^4 n}\right).
```

This uses only the upper bound on the minimum width $r$. It would be insufficient to show large pattern counts on a specially mixed factorization. A negative budget admitting the box suffices even when charged as part of the minimized total.

3. [The transfer (4)–(8)](transfer.md) shows why ignoring a small exceptional set of factors is dangerous. With additive $O(D)$ positive cost, only $pq$ coordinates need more than two patterns, yet those coordinates alone can contribute $`tpq\ln 2`$ to the logarithmic sum. This part also holds for a genuine starting pair $R=C+Q$ of sizes $r,m$. It uses at most $r+O(D)$ positive and $r+m+O(D)$ negative inequalities and preserves the identity and all exposed faces on every price. The common optimizer assumption is retained on the tested rows.

4. [The centered comparison (16)–(22a)](center.md) reduces the test to signed readings of $`((A-B)X)_{ij}`$ dominated by a single nonnegative column vector per tuple. The costs of the dominating vectors have to be actual deficits of points in the original price space. At width $s$ the reverse implication pays $s+pq+2+2tp$ positive factors and at most $2D+2tp+2tqs$ negative inequalities. The latter may exceed counting size. When selected optimizer values are affine in the tuple bits, a sufficiently dilated prescribed box alone can replace the addition with at most $2tp$ further positive factors. Even one segment can violate that affinity.

**First gap.** At a budget $W$ a sufficiently large constant times the minimum plus $D$, the best average logarithmic count plus one is between orders $`n^3/(W\log^3 n)`$ and $`1+n^3/W`$ for $`W=O(n^3)`$. The same estimates hold for the best maximum. At a hypothetical counting budget the upper bound is too large by three logarithmic powers even before asking for a diverging improvement. A useful next test is to rule out or realize (16) at $`O(D\log D)`$, keeping both the common domination **and** the price readings. The signed difference identity alone discards them. Unit box radius also remains open. No upper bound on a genuine correlation sum follows from the restricted table.

## Related work and priority

* The closest local lower bound is the cited (20). Its proof is an input, with no independent verdict supplied here. [Continuous control (32)](../dense-mixtures/repeated.md) at `045ae13d5bd828b1c537374acf54b7b4b91db15c` uses a freely designed addition. [The centered sign box](../sign-cell-control/proof.md) at `bd1bd4a02e622d70f1cfa200eddbc886edd15cab` changes optimizers with the price signs. This test fixes the other box and forbids that change. [Additive redesign](../paired-columns/redesign.md) at `102b0e243cdecb9628ce77ceb4baa7d0a79a1776` pays for the rank of the retained target slack. That cost is already near cubic without an addition here. The transfer leaves explicit exceptions and keeps the old positive cost once.
* [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1 and proof](https://arxiv.org/pdf/1204.0957v3#page=7) give the slack factorization comparison for nested polyhedra, also [published in Mathematics of Operations Research](https://doi.org/10.1287/moor.2014.0694). We use its equation construction for the outer interpretation. It does not prescribe a common optimizer across a price cube or control the supports of column representatives.
* [Strassen, pp. 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1) supplies the seven-product identity. [Wallace, pp. 14–15](https://www.ece.ucdavis.edu/~vojin/CLASSES/EEC280/Web-page/papers/Arithmetic/Wallace_mult.pdf#page=1) describes the three-to-two reduction without carry propagation. Here the extra step is nonnegative payment for the signed products and the gate changes from one fixed set of segment deficits.
* [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bound virtual size by network size. [Black, Hertrich, Kober and Loho, v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) separate ordinary from virtual size for a different family. The restricted-table counterexample imposes a particular summand and counts support variation at minimum width. It establishes no separation of those two global sizes.

The local program and cumulative semantic searches used repeated tuples, translated sums, sign circuits and nonnegative rank. Academic title searches included matrix multiplication, slack factorizations and arithmetic. The offline graph used arXiv 316 through 2026-12-29, S2AG CS v2 dated 2026-11-10, Crossref links from 2026-07 and partial later updates. Citation and reference queries included both `1204.0957` and its journal DOI, `2411.03006` and `10.1137/25M180130X`, `2610.15909`, `2612.21167`, the Strassen and Wallace DOIs and the related `1708.08083` and `10.1007/s11565-019-00318-1`. The original Strassen record lacked local links. Recent citations and non-CS references are incomplete. A [recent assignment-subtrahend record](https://doi.org/10.5281/zenodo.25446092) surfaced in updates but the primary file could not be retrieved. The preprint locators above are the versions compared, with no assertion of identical numbering in journal editions. Priority remains open.

## Verification and replay

* [columns.py](columns.py) uses $Q=C$ at size two per part. All 262,144 entries pass, including 3,328 zeros. Among 1,024 designated sums it tests 1,008 alternative decompositions and verifies four arrays per edge.
* [box.py](box.py) builds separate row and column vectors. It checks 262,144 exact dot products at side two and 72 seeded cases at sides four and eight, including ties. These are checks of the constructed factors, with no numerical estimate of minimum rank.
* [center.py](center.py) checks 165,888 signed probes and 1,327,104 reconstructed slacks on the half grid of fractional labels, including 3,328 ties.
* [Transfer.lean](Transfer.lean) checks the per-edge shift, support under positive mixing, oriented product, gate nonnegativity and cancellation under wire balance, signed recombination and the fractional correction. The eight `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`. The circuit layout and charge bound, geometric constructions, cardinality estimates and (20) remain paper arguments.

Run from the repository root with the pinned Lean 4.19.0 toolchain and sibling mathlib build.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/translation-arrays
python3 -B "$t/columns.py"
python3 -B "$t/box.py"
python3 -B "$t/center.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Transfer.lean")
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```
