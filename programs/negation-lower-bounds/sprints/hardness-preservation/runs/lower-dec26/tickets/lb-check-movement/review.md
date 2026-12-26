# Blocked positions under fair subset sampling

**Confirmed** for [the two finite inequalities in movement.md](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/movement.md) of `lb-host-residues` at `ed790be5712837c50c90802aaa80c1225ea699c3`. The cap on distinct sums is needed only for sets of size $r$. Repeated labels and dependence between coordinates of a group element cause no loss.

Let $U$ have $`m\ge1`$ labelled positions and let $`0\le r\le m`$. Write $`A(T)=\sum_{i\in T}a_i`$ for fixed elements of an abelian group. For each $`R\subseteq U`$ put

```math
 S_R=\{A(T):T\subseteq R\},\qquad
 D_R(x)=\{i\in U\setminus R:x+a_i\notin S_R\}.
```

Assume $`|S_R|\le M`$ whenever $`|R|=r`$, with $`M\ge1`$. Draw $R$ uniformly on that layer, then include each of its positions in $Z$ independently with probability $`1/2`$. For every real $`0\lt\delta\lt1`$, the probability $P$ that $`|D_R(A(Z))|\ge\delta m`$ satisfies

```math
 P\le\sqrt{M(1-\delta/4)^r},\qquad
 \log_2 M\le\delta r/16\ \Longrightarrow\ P\le\exp(-\delta r/16).
```

## Independent proof by squared probabilities

For any intermediate set $R$, let $`p_R(x)`$ be the number of its subsets of sum $x$ divided by $`2^{|R|}`$. Retain only the mass of the event in question and put

```math
 f_R(x)=p_R(x)\mathbf1_{\{|D_R(x)|\ge\delta m\}},\qquad
 B_R=\sum_{x\in S_R} f_R(x)^2.
```

Thus $`B_R`$ is the probability that two independent fair draws on this same $R$ have equal sums and that this common value meets the cutoff. We do not assume independence between blocked positions.

### Adding a single labelled position

Fix $`i\notin R`$, write $`R'=R\cup\{i\}`$ and $`a=a_i`$. For each $x$,

```math
 p_{R'}(x)=\frac{p_R(x)+p_R(x-a)}{2},\qquad
 D_{R'}(x)\subseteq D_R(x)\cap D_R(x-a).
```

The probability identity counts the two disjoint choices for including $i$, even if both give the same sum. The inclusion follows from $`S_{R'}=S_R\cup(S_R+a)`$. An attainable translate of either parent makes the corresponding child translate attainable. In particular a child meeting the cutoff has both parent values meeting it, even if one parent has probability zero.

If $`x\in S_R`$, convexity bounds the child's squared event mass by the average of the two parental squares. If $`x\notin S_R`$, the first parental mass vanishes. The other then contributes at most one quarter of its square. Together,

```math
 f_{R'}(x)^2\le
 \frac{f_R(x)^2+f_R(x-a)^2}{2}
 -\frac{\mathbf1_{\{x\notin S_R\}}}{4}f_R(x-a)^2 .
```

The right side is nonnegative even when the child falls below the cutoff. Sum over $`S_{R'}`$ and translate the second column by $`y=x-a`$. Translation is bijective, including for torsion labels. The result is

```math
 B_{R'}\le B_R-\frac14\sum_{y\in S_R} f_R(y)^2\mathbf1_{\{i\in D_R(y)\}}.
```

### Averaging without replacement

Write $`j=|R|\lt m`$. Sum over all $`m-j`$ distinct outside positions. For each $y$ contributing nonzero mass, at least $`\delta m`$ terms incur the deduction. Consequently

```math
 \sum_{i\notin R} B_{R\cup\{i\}}
 \le (m-j-\delta m/4) B_R
 \le (m-j)(1-\delta/4)B_R.
```

There is a bijection between pairs $`(R,i)`$ with $`i\notin R`$ and pairs $`(R',i)`$ with $`i\in R'`$. Each larger set occurs $`j+1`$ times. Since $`(j+1)\binom m{j+1}=(m-j)\binom mj`$, the next layer average is at most $`1-\delta/4`$ times the current one. Starting with $`B_\varnothing\le1`$ gives $`\mathbb E_R B_R\le(1-\delta/4)^r`$ at the requested layer.

By Cauchy–Schwarz, first across the equally likely sets and then across the values for each set,

```math
 P^2\le\mathbb E_R\left(\sum_{x\in S_R}f_R(x)\right)^2
 \le\mathbb E_R[|S_R|B_R]\le M(1-\delta/4)^r.
```

The logarithmic hypothesis gives $`\ln M\le(\ln 2)\delta r/16\le\delta r/16`$. Using $`\ln(1-\delta/4)\le-\delta/4`$, the logarithm of the positive square-root bound is at most $`-3\delta r/32\le-\delta r/16`$. This also covers $`P=0`$. At $`r=0`$ the first bound is at least one and the second, when applicable, is one. At $`r=m`$ there are no outside positions.

## Checking the pinned proof

I separately checked the two weighted estimates in `movement.md`.

* In a uniform ordering, copying the next fair bit preserves any previous realization for each remaining outside position. The blocked set therefore decreases along the actual draw. Before step $j$, if at least $`\delta m`$ positions are still blocked, a uniform unseen position is blocked and receives bit one with conditional probability at least $`\delta m/(2(m-j+1))\ge\delta/2`$. Write $F$ for the count of these increments and $E$ for the event of meeting the cutoff. Each increment halves $`2^{-F}`$. Dropping the new event indicator in favor of the old one gives the factor $`1-\delta/4`$ per step. Thus $`\mathbb E[\mathbf1_E2^{-F}]\le(1-\delta/4)^r`$ at the end.
* For a fixed order and a fixed terminal sum, consider the tree of bit strings read backwards. At an increment, the common terminal sum and common suffix determine the sum through that bit by cancellation. A zero there would put that value in the earlier support, contradicting the increment. This excludes a zero child **even for a different earlier prefix**. In the unit-mass tree splitting equally only at genuine branches, a leaf gets at least $`2^{F-r}`$. Hence the fair-bit expectation of $`2^F`$ at fixed order is at most the number of terminal sums, bounded by $M$. The argument needs no uniformity over sums or recovery of the increment set from a sum.
* Cauchy–Schwarz on $`\mathbf1_E2^{-F/2}`$ and $`2^{F/2}`$ gives the same bound as the independent proof.

## Frozen tests

**All outside indicators can agree perfectly.** Take $`m=1024`$, $`r=512`$, $`\delta=1/2`$ and every label equal to the integer one. There are $`M=513`$ sums on each such $R$, although the full set has 1,025. Every outside position is blocked exactly when all 512 bits are one. Thus $`P=2^{-512}`$. The wrong law, uniform on the 513 sums, gives $`1/513`$ and would violate (1), since $`513^3(7/8)^{512}\lt1`$. The binary logarithm condition also holds.

**The inclusion uses extension.** For labels $`(1,1,0,1)`$, take $`R=\{1,2\}`$ and $`Z=\{1\}`$. Position four is unblocked. Exchanging the unselected position two for position three with bit zero leaves the observed sum one but blocks position four. Reversing this swap unblocks it. Neither proof assumes monotonicity under such a swap. In the layer count one distinguishes the newly added position and removes that same position in the inverse map.

**Opposite labels and torsion.** [weights.py](weights.py) checks a ten-position population in $`\mathbb Z\times\mathbb Z/2`$ with multiplicities $`(3,3,2,2)`$ for $`(1,1),(-1,1),(0,1),(0,0)`$. With $p$ positive and $n$ negative labels drawn into $R$, the integer value plus $n$ counts selected positives and unselected negatives. It has the fair binomial law on $`p+n`$ trials. The second coordinate is the parity of the unshifted integer value unless a pure toggle is present, in which case each mass splits equally. Outside positive or negative labels are blocked at the corresponding endpoint, both if the endpoints coincide. Outside pure toggles are blocked precisely in the absence of a sampled toggle. Zeros never block. Label multiplicities give the exact layer weights as products of binomial coefficients.

The check uses rational arithmetic on 144 sample compositions, 7,752 weighted transitions and 209 layer tests with $`\delta m`$ ranging from $`1/2`$ through $`19/2`$ in half steps. This includes integral and nonintegral cutoffs, $`r=0`$ and $`r=m`$.

## Formal coverage and replay

[Collision.lean](Collision.lean) proves the two bounds independently for an arbitrary finite set of positions and an additive commutative group. Decidable equality for the finite-set notation can be supplied classically. The ambient group need not be finite. The declaration `chance` averages the fraction of favorable subsets over the uniform layer.

* `average` and `frequency` use the fair-bit law with its full multiplicities. `nested`, `pointwise` and `contraction` prove the loss in squared mass.
* `incidence` and `total` prove the uniform layer estimate. `bound` and `exponential` prove the two conclusions, with the binary logarithm expressed as a ratio of natural logs.
* The pinned [Movement.lean](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/Movement.lean) verifies weighted multiplicities and the reverse bound given cancellation and a covering list. The pinned [finite controls](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/movement.py) replayed 156,960 ordered samples, 66,804 fibers and 1,236 paired checks. The controls test finite instances. The new Lean proof covers the general inequalities.

Lean 4.19.0 passed at trust zero with warnings fatal. The new proof uses Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed dependencies were subsets of `propext`, `Classical.choice` and `Quot.sound`. From the checkout root with that local build, run

```sh
set -eo pipefail
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-movement/weights.py
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-movement/Collision.lean)
src=ed790be5712837c50c90802aaa80c1225ea699c3:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues
git show "$src/Movement.lean" | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
git show "$src/movement.py" | python3 -B -
```

## Exposure, prior work and decision

**Exposure.** This reused session included earlier K3 and matching reviews, vector labels, signed restrictions, Hall and density estimates, fixed-weight exchanges, covers, joins and rank arguments. I knew related concentration and slice arguments. The [freeze and pin](../../results/lb-check-movement.json) record the first adverse test and exposure before this assignment's evidence and broader searches.

**Comparison.** [Paturi, Pudlák and Zane, FOCS 1997, section 2](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1997_focs.pdf#page=3) use forced bits in a prefix-free encoding. See also the [1999 journal publication](https://cjtcs.cs.uchicago.edu/articles/1999/11/contents.html). In the pinned argument the forcing comes from an unavailable translate given a terminal value and suffix. The squared-mass proof uses just the fair-bit partition, translation, finite counting and Cauchy–Schwarz. It has no external theorem premise.

**Priority open.** I compared program, historical and public records on blocked positions, reverse moments, forced branches and collision probability. Some historical vectors were stale. The local CS citation snapshot dated 10 November 2026 covers citing years from 2020 and abstracts from 2018, with Crossref through July 2026 and arXiv metadata through 25 December. The conference DOI returned a sample of later citations but no outgoing references. The journal DOI had no resolved local citation record. This is incomplete priority coverage.

**Scope.** Confirm only the two finite probability inequalities under `family`. The result asserts existence in a support and gives no computational cost or verdict on applications.
