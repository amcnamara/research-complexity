# Cheap pairs can hide a linear cost for a Hamming ball

**REUSE · candidate separation.** On $`h=2^d`$ cube rows, the exact singleton report costs $h/2$ bits. The [proof](proof.md) gives two different thresholds for keeping the extra cost sublinear. Both families include all singletons.

| Additional requests | Exact criterion for $`Q=h/2+o(h)`$ |
|---|---|
| All two-element subsets of radius-$`r`$ balls | $`r=o(d)`$ |
| All whole balls of radius $r$ | $`r=o(\sqrt d)`$ |

At $`r=\lceil\sqrt d\rceil`$ the pair cost $`Q_P/h`$ tends to $1/2$, while the ball cost $`Q_B/h`$ satisfies

```math
1-\frac{\ln 2}{3}-o(1)\le Q_B/h\le1-\Phi(-2)+o(1).
```

The two constants are about $0.7690$ and $0.9772$. Here $`\Phi`$ is the standard normal distribution function. Thus going from pairs to a whole ball costs at least $`(1/2-(\ln 2)/3-o(1))h`$ extra bits, even though the ball reader learns more supplier entries. The exact critical constant is open.

The supplier privately sends $h$ bits on an arbitrary word in $`[h]^h`$ before the request. The observer knows that message, the request and one arbitrary binary table. The reader knows all requested rows and their entries. After the report it may choose any one row and must recover its table bit exactly. The codes are deterministic with fixed message lengths and free local computation. Each optimum allows its own supplier map and uses one public decoder across all requests and supplier messages.

## What separates the two optima

**Balls.** Choose a cell containing at least $`h!/2^h`$ permutation words. For each table index consider the rows at which that index is possible in the cell. A ball requires the index exactly when its center is within distance $r$ of this support. A whole neighborhood therefore contributes to the sum over centers. The [permutation count](proof.md#one-cell-tested-on-permutations) controls a geometric mean of the support sizes up to a factorial correction. [Iterated vertex expansion](proof.md#ball-requests) converts that control into a lower bound on the arithmetic mean of the neighborhood sizes. At the critical radius the resulting factor in the odds of membership exceeds four for large $d$. Inequality (6) gives the lower constant. For the upper constant, name sets of letters absent outside two opposite tails of the cube. Every ball misses at least one tail, so the observer can omit its named letters.

**Pairs.** The co-occurring pairs are exactly those at distance at most $2r$. A path replacing at most $2r$ coordinates at a time between independent uniform endpoints gives [the lower bound (9)](proof.md#pair-requests). For the upper bound, give each row all projections to $`k=\lceil\log_2(d/r)\rceil`$ coordinates in the regime $`r=o(d)`$. Two close rows disagree on only a small fraction of these labels. For whole balls the analogous successful labels are points within a radius below $d/2$ by a slowly growing multiple of $`\sqrt d`$. In both cases [the code](proof.md#one-decoder-and-the-two-low-cost-constructions) pays for a single public report list. In the low-cost regimes the bounds on the excess fractions are

```math
\begin{aligned}
Q_B/h-1/2&=O\left(\alpha\sqrt{\ln(1/\alpha)}\right),\qquad \alpha=r/\sqrt d\to0,\\[0pt]
Q_P/h-1/2&=O\left(\rho\ln(1/\rho)\right),\qquad \rho=r/d\to0.
\end{aligned}
```

**Dependence on earlier candidates.** The supervisor proposed testing ball labels, summing over centers after deletion and comparing coordinate projections. Equation (8) verifies the deletion test for [sb-incidence](https://github.com/amcnamara/research-complexity/blob/6ca9000e077b4f0976e5b2f054eb5b7bcfc62ae1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-incidence/proof.md). Even deleted centers still define original requests. The quantitative lower bounds bypass the earlier recursive label extraction. The proof rederives the permutation estimate for all rows and the label coding bound with no exceptional rows. It reuses earlier arguments on both sides. This is a deduction by the same researcher, pending independent review.

## Exact checks

Run `python3 -B check.py` here. The [replay](check.py) uses integers and rational bounds.

* **Square, radius one.** The exact optima are $2$ bits for singletons, $3$ for pairs and $4$ for balls. A cell must contain at least two permutations since $`4!\gt2^4`$. Among all $`65536`$ binary incidence matrices, $`24791`$ allow at least two permutations. The smallest maximum projection unions on these matrices are respectively $2,3,4$. The check also tests Brégman's inequality for every positive permanent here. For pairs, four products of lists cover the words missing a letter. Twelve more fix the first two distinct entries and allow either remaining letter on each of the last two rows. Each pair union misses an index. Complete that table bit to even parity and send the first three bits. All $`40960`$ word, request and table combinations pass.
* **Supports and deletions.** Through dimension four the replay checks $`262938`$ nonempty support and radius cases. It verifies the neighborhood identity and growth bound by squaring integer inequalities with sign checks. In dimension three it checks (8) for all $`3072`$ combinations of request radius, ball label radius and deletion set. Omitting the deleted centers would violate the lower bound in $`2014`$ cases.
* **Paths.** Through dimension five all $`6372`$ ordered endpoint and radius cases give the claimed distance test and uniform intermediate marginals. Projection counts pass for all $`5740`$ legal cases, including repetitions. Through dimension three the path estimate is also checked on every support.

**Finite critical instance.** For $`d=4096`$ and $r=64$, the replay certifies

```math
0.7689\lt Q_B/h\lt0.979,\qquad 0.5076\lt Q_P/h\lt0.658.
```

In particular the gap exceeds $0.11h$. These are bounds on the optima. The calculation evaluates the finite inequalities without constructing the cube. It checks $`(1+\sqrt{2/d})^r\ge4`$ exactly, uses $`\ln2\lt0.6932`$ in (6), counts the two tails by binomial recurrence and uses $`\ell=32`$ in (9). In (10) use $k=6$, $`\eta\le12/64`$, $`b/h=1/64`$, mark hit probability $`p\le0.5001`$, $`ta\le-\ln(1-p)\le0.70`$ and tail allowance at most $0.0001h$. Truncated positive exponential series verify the two logarithm bounds. Rounding the list union costs at most one bit and the common decoder adds at most $d+2$ bits.

## Formal coverage

[Balls.lean](Balls.lean) proves `balls` from the one-step neighborhood estimate, the cap for each center and the factorial and log bounds in (4). The number of indices is $h$. Set $`s=\sqrt{2/d}`$, $`E=E_h`$ and let `A i n` be the closed $n$-neighborhood of support $`A_i`$. The theorem gives both the small-factor bound (5) and the critical bound (6) on the report after summing over centers. The lemma `half_line` uses a supporting line at $1/2$ in logarithmic coordinates in place of Jensen. The theorem `pairs` obtains (9) from (4) and the summed path inequality with $`L=\ell`$.

The protocol-to-union reduction, permutation count, cube section induction, path coupling, upper codes and asymptotic limits are hand arguments. All eight `#print axioms` checks report only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from this directory with the pinned sibling packages.

```sh
file="$PWD/Balls.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

## Prior work and decision

* [Christofides, Ellis and Keevash, Theorem 3, v1 of 16 March 2012](https://arxiv.org/pdf/1203.3699v1#page=3), also [published 8 November 2013, p. 4](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i4p15/pdf/#page=4), give the one-step cube vertex boundary bound used here. Their proof by sections is included in brief in the derivation. [Radhakrishnan, JCTA 77, 1997, pp. 161–164](https://doi.org/10.1006/jcta.1996.2727) gives the entropy proof of Brégman's permanent bound. These are established ingredients. The calculation here combines a logarithmic constraint from the supplier with expansion on the supports of its columns.
* [Panigrahy, Talwar and Wieder, v1 of 3 May 2010, pp. 3–4, Definitions 1.1 and 1.3 and Theorem 1.4](https://arxiv.org/pdf/1005.0418v1#page=3) turn vertex expansion into deterministic cell-probe lower bounds under strong independence for graphical neighbor search. The query obliges an answer when the stored neighbor is unique. Here every row in a ball remains selectable after a single report, and different rows may demand the same table bit. The cost is report length given a private supplier message.

The 27 December 2026 search covered the program and historical indexes, semantic paper search, full texts, the academic graph and primary papers. Terms included Hamming balls, vertex isoperimetry, metric expansion, graphical neighbor search and projection unions. The shared queue indexed both cited preprints. The snapshot had arXiv changes through 25 December and S2AG CS v2 of 10 November with CS endpoints and citing years from 2020. Citation and reference queries used both the arXiv and publication identifiers for the cube inequality and neighbor search, and the journal identifier for the permanent argument. Some reference lists were empty, the cube preprint lacked a linked citation record, and historical vectors were stale. The comparison uses the linked editions. Priority is open.

**Decision.** Reject pairwise cost as a predictor of simultaneous cost even on this symmetric family. Retain both threshold claims for independent review. Check the logarithmic conversion at the critical radius and the coverage argument on repeated entries first. The gap between the two ball constants in (2) is a separate question. There is no transfer here to noisy answers, efficient construction or unrestricted computation.
