# From independent masks to one decision on both closures

**Confirmed as a conditional implication.** This checks the [conversion](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/conversion.md) in `l3-rare-paths` at `28bdab4901feecae817480c60c4cc9a28142e412`, including the [parent record](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-rare-paths.json) in the pin. For $`n=P=16v`$, integer $`16\le g\le\log_2 n`$ and $`D=1+\lfloor n/g\rfloor`$, the two promised positive decision bits of size at most $s$ imply one deterministic nonuniform zero-error circuit with

```math
 \#\mathrm{NOT}\le\lceil\log_2 D\rceil,\qquad
 \mathrm{size}=O\big(D^3(2^{5g}(s+1)+D)+n^2\big).
```

The constants are uniform. The positive bits themselves remain an assumption. The proof below fixes a common list of trials for every mask by integer averaging. Three prefix conditions for one mask control **all** guesses and right sides on it. This also explains why the parent can take majorities separately for the guesses.

Use the [labelled Lift2 ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). Constants, split trees, requests, matching and first-core singleton charge are fixed before any circuits. Retain [induced packing, Index lifting at the fixed alphabet and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), with $`q_{\mathrm{Index}}=2^{32784}`$. The upper implication needs only the supplied graph and odd charge. Charge each binary AND, binary OR and unary NOT once, including shared producers and input complements. Inputs, constants, wires, depth and fan-out are free.

## Why the target is sufficient

Use the [given columns](https://github.com/amcnamara/research-complexity/blob/8d4425deedf43343a0c29b6b954e6a9be75ac714/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) over the binary field. At a star $z$ of vertex $i$ the column is $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$. Write $`\tau=e_*`$. Define $`f(S)`$ to mean that $`Ax=\tau`$ has a solution supported on the enabled mask $S$.

* The positive set $U$ consists of supersets of coherent binary edge-address rows. Select a contained row. Each chosen edge entry occurs twice and the charge sums to one.
* The negative set $V$ consists of subsets of words allowed by common binary two-entry edge tables satisfying the prescribed local parities. Take the table values as coefficients and one on the target entry. This functional kills every enabled column by local parity and takes one on $`\tau`$. Subsets preserve this obstruction.

Thus computing $f$ even in the gap suffices. The auxiliary row-space test below measures a dimension. It never treats an arbitrary row-space vector as this separating functional.

## The two calls and three prefix conditions

Partition the weights into $D$ intervals $`I=[a,\min(a+g-1,n)]`$ with $`a=0,g,\ldots,(D-1)g`$. In a trial take a binary matrix $H$ with $`n+4g`$ rows and $n$ columns, using its first $m$ rows $`H_m`$ for a call. Matrices, lengths, intervals and right sides are fixed in each circuit before its input.

1. On $S$ in $I$ use the promised bit for $`Ax=\tau,\ H_m x=y`$, with $x$ supported on $S$. Require correctness only if $`H_m`$ is injective on $`K=(\ker A)_S`$.
2. On the complement in the reflected interval $`[n-\min(a+g-1,n),n-a]`$ use the bit for $`H_m x=y`$ with $`x\in E=\mathrm{row}(A)_{\bar S}`$. Require correctness only if $`H_m`$ is injective on $E$.

A subscript on a space restricts support. The hypothesis supplies a separate positive AND/OR circuit on the whole cube for each type, each interval of at most $g$ weights, each matrix with $n$ columns and at most $`n+4g`$ rows, and each matching right side. It may answer arbitrarily outside its promise subject to that syntax. No independence flag is available.

For analysis only, put $`w=|S|`$, $`R=\mathrm{rank}(A)`$ and $`r=\mathrm{rank}(A_S)`$. Then $`d=\dim K=w-r`$ by rank-nullity and $`e=\dim E=R-r`$ by restricting rows to $S$. Call a trial good at $S$ if

```math
 \begin{aligned}
 H_{e+g-1}&\text{ is injective on } E,\\[0pt]
 H_{d+g}&\text{ is injective on } K,\\[0pt]
 H_{\max(0,d-g)}&\text{ maps } K\text{ onto its entire output space}.
 \end{aligned}
```

Injectivity persists on longer prefixes and surjectivity on shorter ones. The zero-row map is onto its zero-dimensional codomain. None of these mask-dependent indices is supplied to a gate.

## Why arbitrary answers cannot escape the guard

Use the guesses $`q=0,g,\ldots,a`$. For each let $`T=R-a+q+2g`$, an integer which may be negative. A guard $`G_q`$ is zero for $`T\le0`$ and one for $`T\gt n`$. Otherwise, on the complementary mask form the following auxiliary OR. For $`j=T,T+g,\ldots`$ through $n$, use $`m=j+2g`$ and try every right side with the first $`j-1`$ positions zero and the remaining $`2g+1`$ positions **not all zero**. Let $`B_j`$ be the OR for that index. Take the OR over these $j$.

The guard on $S$ is the dual of this positive circuit. Swap AND with OR and swap the constants while keeping the inputs in their original polarity. Induction on gates gives the complement of the OR on $`\bar S`$, including for arbitrary outputs of the subcircuits. Sharing is preserved. There is no physical input inversion.

For a good trial,

```math
 r+q+g\ge a\ \Longrightarrow\ G_q=1,\qquad
 r+q+2g\le a\ \Longrightarrow\ G_q=0.
```

Indeed, in the first case $`T\ge e+g`$. For every attempted $j$ the first $`j-1`$ rows already distinguish all of $E$. The zero prefix forces the zero vector and it cannot give a nonzero suffix. In the second case $`T\le e`$. If $`T\gt0`$, take the last grid point $`j\le e`$. Then $`j\le e\lt j+g`$. Some nonzero vector of $E$ vanishes on the first $`j-1`$ rows by dimension. The $`j+2g`$ rows are injective on $E$, so its suffix is nonzero and the corresponding trusted bit fires. The constant cases respect both implications. This uses the **same nested rows** for all $j$. It needs no conclusion about the other terms when one trusted term fires.

At guess $q$ use $`m=q+4g`$ target rows and require a zero prefix of length $`l=\max(0,q-g)`$. OR the target bits over **all** suffixes, now including zero, to get $`C_q`$. Output the trial bit $`\bigvee_q(G_q\land C_q)`$.

* If a guard passes, $`r+q+2g\gt a`$. As $`w\lt a+g`$, we have $`d\lt q+3g`$. Thus $`m\ge d+g`$. Every target answer at that guess is trustworthy. A false target cannot pass.
* If the target is true, take $`q=g\lfloor\max(0,a-r)/g\rfloor`$. It is on the grid, its guard passes, and $`q\le d`$. Thus $`l\le\max(0,d-g)`$. Correct any solution by adding a vector of $K$ canceling its first $l$ outputs, using surjectivity. Its suffix is among the trusted calls. This works also for $`r\gt a`$ with $`q=0`$.

This proves correctness on every good trial. It separately supplies guard correctness in the two specified ranges, soundness of $`C_q`$ whenever $`d\lt q+3g`$, and completeness at the selected guess. Consequently the same argument works for separate guard and target majorities as soon as a strict majority of trials are good on the input.

## A common deterministic list

The statement quantifies over **every** matrix. Choose uniformly among all binary matrices of the stated dimensions. For a fixed mask, the following counts apply.

* For a nonzero vector in a space of dimension $u$, its first $m$ outputs are uniform. Add any prescribed string to the first $m$ entries of a column indexed by a nonzero coordinate. This translates the output by exactly that string. Thus the fraction missing injectivity on that space is at most $`(2^u-1)2^{-m}`$.
* If the map to $m$ outputs fails to be surjective, some nonzero combination of those rows is zero on a basis of the space. For a fixed combination the $u$ evaluations on the basis are uniform. One selected row can be translated by a functional with any prescribed values there, extending the basis to the ambient space. The failure fraction is at most $`(2^m-1)2^{-u}`$.

The three bad events therefore have fractions at most $`2^{1-g},2^{-g},2^{-g}`$, respectively, with the last zero for an empty prefix. Their union has fraction at most $`2^{2-g}`$. No union over suffixes or guesses is needed. The [pinned argument](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/conversion.md#calls) also gives the same individual estimates under uniformity of each nonzero row combination. For any fixed nonzero vector all nontrivial parities of its image are then fair, which by binary character orthogonality makes the whole image uniform.

Here is a direct way to fix the draws. Give each of the $`2^n`$ masks initial weight one. On each draw multiply a mask's weight by $`2^{g-2}`$ if bad for it, and by one otherwise. The average new total over all matrices is at most twice the old total. Choose a matrix attaining at most this average, with repetitions allowed. After $`t=4D+1`$ choices the total is at most $`2^{n+t}`$. A mask bad on at least half the draws would alone contribute at least $`2^{(g-2)t/2}`$, more than this total since $`n\lt gD`$ and $`g\ge16`$ imply $`(g-4)t\gt2n`$. This is a nonuniform existence proof. The input sees one fixed circuit with no random bits.

The [parent's fixing step](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/conversion.md#one-deterministic-circuit-for-all-masks) uses independent repetitions and a union bound. For any one required answer its relevant exceptions total at most $`2^{1-g}`$. Even using the simultaneous bound above, $`2^t(2^{2-g})^{t/2}\le 2^{-tg/4}`$ for this range of $g$. With its odd $`t\ge16n/g`$ the union over all masks and polynomially many indices is safe. The estimates concern answers whose correctness is needed, regardless of any others on the same mask.

## Physical gate audit

All trial bits in a window are positive. A call has at most $`n+4g`$ rows, since $`j\le n`$ and $`q\le a\le n`$. The number of suffixes is $`2^{2g+1}-1`$ at an auxiliary index and at most $`2^{5g}`$ for each target guess.

* Within a window the positive thresholds $T$ in range are congruent modulo $g$. Their lists of $j$ are suffixes of one grid with at most $D$ entries. Compute each auxiliary OR once and share the suffix ORs, then dualize the entire shared computation. There are at most $D$ target guesses. Including binary combination gates, a trial costs $`O(D2^{5g}(s+1))`$ per window.
* Take a majority of the whole trial bits in each window. Prefix threshold tables on $t$ inputs cost $`O(t^2)`$ gates. A table entry is the old threshold OR the new input AND the old threshold one lower, with constant boundary values. This version costs $`O(D^3 2^{5g}(s+1))`$ across all windows. The separate majorities in the parent add at most $`O(D^4)`$ overall, within the claimed price.
* Compute all raw weight thresholds once by the same recurrence in $`O(n^2)`$ gates. Write $`p=\lfloor w/g\rfloor\lt D`$, $`h=\lceil\log_2 D\rceil`$. Pad the rightmost end to $`2^h`$ leaves with inactive answers. Start with one true flag. At depth $`b\lt h`$, parent $i$ uses the threshold $`w\ge g(2i+1)2^{h-b-1}`$, constant false above $n$. OR the products of parent flags with their thresholds. Use the aggregate for right children and its **single** complement for left children, conjoining each with its own parent flag. The unique live index after $b$ levels is $`\lfloor p/2^{h-b}\rfloor`$. Exactly one window is read by the final OR of flag-answer products. With $u$ parents a level costs $`u+(u-1)+1+2u=4u`$ gates, including one NOT. Routing and readout thus cost $`O(D)`$, with exactly $h$ NOTs before simplification.

This proves the stated bound with every producer charged. For $`s=O(n^b)`$, fixed $`0\le b\lt5`$ and $`g\le c\log_2 n`$ with fixed $`0\lt c\le1`$ and $`5c\lt5-b`$, it is $`O(n^{3+5c+b}+n^4+n^2)=o(n^8)`$. Hence the literal cap holds eventually. The constant in this last asymptotic specialization can depend on the stated bound for $s$.

## Independent tests and coverage

I froze the risk that arbitrary answers on dependent sets could overwhelm the intended signals, with extra checks for the zero word, complementary inputs and padded thresholds. The review record discloses prior work including span tests, windows, projections, shared selectors and the earlier path review. I checked the assigned statement after the recorded freeze and default pin.

Run `python3 -B verify.py` here with the checkout's Lean toolchain and adjacent math workspace. [The driver](verify.py) checks all 32 pinned hashes from the published result. It retrieves [Rare.lean](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/Rare.lean), [windows.py](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/windows.py) and its [support functions](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/cuts.py) by revision. The conversion test reproduced 6,710 cases and 5,545 guard checks with 212 untrusted calls. The other experiments in that script are outside scope.

[Independent controls](check.py) gave these results.

* On the four-regular complete graph of order five, all 1,024 coherent rows hit the target. All local table restrictions were checked, including 10,240 allowed entries.
* A 12-column example with duplicated, dependent and zero columns tests both extremes for untrusted answers. It checks the deterministic trial implication at widths one through three, below the asymptotic range to expose failures. Of 110,592 mask, width and matrix combinations, 42,128 met the three conditions, including 28,700 with both spaces nontrivial. Both extremes gave the correct bit on every good combination. Removing the guard permitted 123 false positives. Allowing the auxiliary zero suffix permitted 32,592 false negatives. These are controls on the logic of a trial, with no extrapolation of small-width probabilities.
* 91,543 routing cases include the last singleton window, final truncated windows and padding past a power of two.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with zero trust and warnings fatal. The ten independent and six pinned axiom reports used subsets of `propext`, `Classical.choice` and `Quot.sound`. The pinned lemmas check target adjustment, suffix tests and the guarded window given their hypotheses. The independent formalization covers the following steps.

| File | Checked conclusion |
|---|---|
| [Trial.lean](Trial.lean) | The common prefix guarantees and local test implications suffice for the disjunction over guesses, including thresholds outside the range. |
| [Counting.lean](Counting.lean) | Injective translations bound a fibre. Witness counts and a cover give each prefix estimate and the joint bound. |
| [Fixing.lean](Fixing.lean) | A finite one-mask bound gives one list of $`4D+1`$ trials with a strict good majority on every mask. |
| [Wires.lean](Wires.lean) | Dualizing the gate list preserves its length and complements the answer on complemented inputs. The aggregate selector has a unique live index and reads the designated output. |

The column interpretation, dimension identities, linear translations, connection of the promised calls to these lemmas and physical size estimates remain hand proofs.

## Comparison and scope

The [Lift2 basis review](https://github.com/amcnamara/research-complexity/blob/b3c8fa95c74fdef8fd069aaaa712569ae5ebe260/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-bases/review.md#second-inequality-audit-of-the-pinned-proof) uses random completion with prescribed endpoint conditions. The [earlier window review](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#recounting-the-shared-gates) already counts a shared inversion per selector level. Here the complementary row-space guard protects a target test that has no guarantee at all on dependent active positions.

Forbes and Guruswami give the uniform restriction of a dense random map to independent columns in [Lemma C.1](https://arxiv.org/pdf/1411.7455#page=39) of the preprint ([conference record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX-RANDOM.2015.800)). Kardeş [v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives interval simulation with a width-dependent polynomial exponent and fixed NOT savings. The implication here keeps the price of the independent calls explicit as the width grows.

After freezing I searched program and local records lexically and semantically for independent active columns, complementary guards and shared threshold selection. The historical index and some vectors were marked stale. I checked the partial S2AG CS snapshot of 10 November 2026, arXiv metadata through 25 December, Crossref to arXiv from July and the 26 December Kardeş update, including both citation directions for the preprints and their DOI spellings. The conference DOI for Forbes and Guruswami had no local match. Backward references, older citing work and equivalence of editions remain incomplete. Priority is open.

This verdict covers the conditional conversion only. It neither supplies positive circuits at the required sizes nor verifies the parent's physical installation, observer bounds, cross-order claims or converse. The next missing input for this route is a uniform size guarantee for the two positive bits on the required independent masks as $g$ grows.
