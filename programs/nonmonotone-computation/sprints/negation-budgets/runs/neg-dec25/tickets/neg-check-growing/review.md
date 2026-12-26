# CHECK · Removing a growing number of NOT gates

I confirm both implications of [the assigned statement, equation (1)](https://github.com/amcnamara/research-complexity/blob/394af06e7b32732bdc504957785569f8553e7453/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-062058-growing.md#claim). I reviewed the single supervisor report at `394af06e7b32732bdc504957785569f8553e7453` under `neg-share-eliminate`. The [review record](../../results/neg-check-growing.json) contains the freeze, exposure, historical pin and SHA-256 digest. The [authorization](https://github.com/amcnamara/research-complexity/blob/f9a4649e09eb7ea32f0173fcae935389c3788a3e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-hour-03.md#L68) excludes the later extension.

| Verdict | Hardness input | Exponent parameter |
|---|---|---|
| **Confirmed given the sparse premise** | Exponential exact monotone matching size in the shore size on a degree-three host at every large size | $`\theta=1`$ |
| **Confirmed given the Hall premise alone** | The assigned rectangle separator bound with its exact orientation and range | $`\theta=1/32`$ |

Both use ordinary polynomial-size matching circuits. Fix $`a\gt1`$, integer schedules $`0\le p=o(\ln N)`$, $`1\le d=O(\ln\ln N)`$ and any one of the four ordered choices of formats. Exact means deterministic. Randomized means a finite input-independent distribution with success at least $2/3$ on **each** input. Use $c=1$ and $c=3$ respectively. All gates count, including input negations. The basis is binary AND and OR and unary NOT with free inputs, wires, constants and sharing. Depth and nonuniform redesign are unrestricted. Both caps apply to every positive-mass draw.

```math
t=c_t(2^p-1)+1,\qquad A=c_s(2^{p+d}-1),\qquad
b=1+\lfloor A/t\rfloor,\qquad
H(N)=\frac{b^\theta}{1+\theta\ln b/\ln\ln N}.
```

Here $`c_s,c_t`$ refer to source and target. Assume $`b\ge2`$ eventually. At infinitely many lengths there is one total increasing output essential in each of the $N$ independent bits. Its source uses at most $`N^a`$ gates and $p+d$ NOTs. Every target for the same output with at most $p$ NOTs needs size at least $`N^{(1-o(1))aH(N)}`$. The witness may depend on the formats, schedules, premise and length.

**Exposure.** I had checked eleven earlier tickets, including the fixed-budget comparison, dyadic sampling and a clipping argument. I knew the rank and replication methods and both hardness inputs. I had seen the growing-deletion title, a link and the allocation distinguishing the inputs. I froze the jumping-budget test at 07:40:47 UTC. Before pinning I recorded a different stopping rule for the lengths and checked its central finite inequalities in Lean. This was a statement-first check with prior exposure.

## Two routes to the seed

Write $M$ for minimum exact monotone size. In each case we need a total increasing bit $`f_m`$ of ordinary size $`s_m=\mathrm{poly}(m)`$ on every sufficiently large number $m$ of bits with $`\ln M(f_m)\ge c_0m^\theta`$ for some fixed $`c_0\gt0`$. Padding this seed with ignored inputs is harmless.

* **Sparse.** Use $`\lfloor m/3\rfloor`$ vertices per shore. Give each host edge a distinct slot among three at its left endpoint. Ignore unused slots and the remainder. Identifying the slots with their original variables and fixing all extras to zero carries any monotone circuit back to the host at no gate cost. For the ordinary circuit wire the slots into the full board and put constants on nonedges. The assumed exponential lower bound gives $`\ln M(f_m)=\Omega(m)`$. No uniform generation of the host is needed. I use the [degree-three theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) as an external input. The [HOST receipt](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) describes a separate build.
* **Hall.** On the first $`n^2`$ inputs with $`n=\lfloor\sqrt m\rfloor`$ use exact matching. Every permutation passes. Deleting the indicated rectangle leaves its $k$ rows only $k-1$ possible neighbors, so every such board fails. Take $`k=\lfloor n^{1/16}\rfloor`$ once $`n\ge2^{200}`$. After restriction of unused bits the [given separator bound](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) gives $`\ln M(f_m)\gt(k/200)\ln n=\Omega(m^{1/32}\ln m)`$. This uses no sparse host. Only the power of $m$ is needed below.

## Independent test with a stopping rule on the length

My concern was that the branching factor could change at precisely the length chosen for padding. I first choose actual integer lengths. At no stage do I transfer a budget to a nearby length. For a sufficiently small fixed $`\varepsilon\gt0`$ put

```math
\sigma=1-\varepsilon/8,\quad
\alpha=1-\varepsilon/2,\quad
\beta=1-\varepsilon/4,\quad \alpha\gt2^{-\theta/4}.
```

Start at an arbitrary sufficiently large integer $`N_0`$. Set $`X_i=\ln N_i`$, $`W_i=\ln X_i`$, $`b_i=b(N_i)`$, $`r_i=\theta\ln b_i`$ and take

```math
N_{i+1}=\left\lceil\exp\left(\alpha X_i H(N_i)\right)\right\rceil .
```

Since $`t\ge2^p`$, we have $`b\le1+3\cdot2^d`$ and $`\theta\ln2\le r_i\le C W_i`$ for a fixed $`C\gt0`$. The ideal increase in $W$ before rounding is $`r_i+\ln\alpha-\ln(1+r_i/W_i)\ge r_i/2`$ when $`W_i\ge4`$. The ceiling adds at most one to $`X_{i+1}`$, absorbed uniformly by the difference between $`\beta`$ and $`\alpha`$. In particular

```math
W_i+r_i/2\le W_{i+1}\le W_i+r_i,\qquad
X_{i+1}\le\frac{\beta X_i b_i^\theta W_i}{W_i+r_i}.
```

Stop at the first $k$ with $`W_k\ge X_0/W_0^2`$. The lower bound on increments ensures termination. The upper bound gives $`W_k\le(1+C)X_0/W_0^2=o(X_0)`$ and $`k\ln(1+C)\ge W_0-3\ln W_0`$. Now choose $`m+1=\prod_{i\lt k} b_i`$. Two inequalities control the available space and the terminal hardness separately.

```math
\begin{aligned}
\theta\ln(m+1) &\le 2(W_k-W_0)=o(X_0),\\[0pt]
X_{i+1} W_{i+1} &\le \beta b_i^\theta X_i W_i,\\[0pt]
\frac{X_k}{(m+1)^\theta}
&\le\beta^k X_0W_0/W_k\le\beta^k W_0^3=o(1).
\end{aligned}
```

The last limit follows from $`k=\Omega(W_0)`$ at fixed slack. Thus $`m\to\infty`$, $`m=N_i^{o(1)}`$ for every stage, and the seed beats a log size cap of $`\sigma a X_k`$. The denominator of $H$ pays for the increase in $W$ even on a long jump.

**Check against the pin.** In the [report's notation](https://github.com/amcnamara/research-complexity/blob/394af06e7b32732bdc504957785569f8553e7453/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-062058-growing.md#the-schedule-must-precede-the-seed), the stop instead depends on $`D_i=L_i/W_i^\theta`$, where its $`W_i`$ counts weights. The ratio $`D_{i+1}/D_i`$ lies between a positive constant and $`\rho\lt1`$, since $`\ln U_i=O(x_i)`$. The growth factor for $`L_i`$ exceeds one by a fixed amount. For $`x_i\gt1`$ the factor increases with $`U_i`$, and its value at $`2^\theta`$ tends to $`\rho 2^\theta\gt1`$. Thus $`D_r`$ is within constant factors of $`1/\ln T`$, with $`r=\Theta(\ln T)`$. Multiplying $`x_{i+1}\le x_i+\ln U_i`$ by $`D_{i+1}`$ gives $`x_r/T=O(\rho^r(\ln T)^2)=o(1)`$. This validates the last width there as well. Changing its $`x_i`$ by $O(1)$ to $`\ln\ln N_i`$ changes the denominator by $`O(1/x_i)`$ uniformly.

## Finding a single expensive parent

Partition the weights from zero through $m$ into intervals of $`\prod_{j\lt i} b_j`$ consecutive weights at level $i$, aligned from zero. A clip agrees with $`f_m`$ in the interval, is zero below it and one above. Write $`C_i`$ for the maximum of $`\ln(1+M)`$ over the level.

At weight $z$, the complement of an input equals the test that at least $z$ of the remaining bits are one. All thresholds of $l$ bits take at most $`2l^2`$ gates by updating counts one bit at a time, using the two possibilities for that bit. Evaluate both signs of each ordinary gate by De Morgan duality, swapping wires at a NOT, then impose the lower and upper weight cuts. Each leaf needs at most $`2s_m+O(m^3)`$ monotone gates, including endpoint layers. Hence $`C_0=o(X_0)`$, while $`C_k\ge c_0m^\theta\gt\sigma a X_k`$. Take the first violation of the cap and the maximizing clip $h$ there. Its children are all cheap at the preceding level $i$.

```math
M(h)+1\gt e^{\sigma a X_{i+1}},\qquad
M(\text{each child})\le e^{\sigma a X_i}.
```

There is no need for the level maxima to lie on one path. The parent is increasing and nonconstant, so it preserves both endpoints. From now on evaluate all parameters at the **same** $`N=N_i`$. The quantities $`m,t,b,2^{p+d}`$ are uniformly $`N^{o(1)}`$ along these stages. In particular $`tm\lt N`$.

## Source cost, including each draw

Let $F$ be the OR of $t$ disjoint copies of $h$. For one copy let $j$ be the child index of the current weight, numbered from zero and clamped at the ends. In the score $2j+h$, the cut at $2l$ is a weight threshold for $`1\le l\le b-1`$. The cut at $2l+1$ is child clip $l$ for $`0\le l\lt b`$. This holds even outside the parent interval. All scores share their own copy's weight tests.

Put $`R=\sum_j w_j`$ where $`w_j`$ denotes the child index on block $j$, and write $`D=t(b-1)\le A`$. The global score is $2R+F$. I used counting in place of merging. For each copy the number of true even cuts is $`w_j`$ and the number of true odd cuts is $`w_j+h_j`$. Count the even lists for $R$. To obtain all cuts of $R+F$, switch just one list to odd and take the OR of the resulting tests over the choice of list. This works because

```math
R+F=\max_{1\le j\le t}\left(w_j+h_j+\sum_{l\ne j}w_l\right).
```

These are exactly the two counts needed for even and odd cuts of the global score. Each count uses at most $D+1$ bits.

For an exact source read parity on positions zero through $2D+1$. It has $D$ falls. For a randomized source keep the endpoints and assign the successive interior pairs $`(1,2),(3,4),\ldots`$ the words `10`, `00`, `11` cyclically with a uniform initial phase. Each position is correct in at least two phases. A fall occurs only within `10`, giving at most $`\lceil D/3\rceil`$ per phase. In both formats the number of falls is at most $`2^{p+d}-1`$ by the definition of $A$.

Cut the row immediately after each fall. Pad the increasing runs with empty runs at the right to get $`2^{p+d}`$ leaves of a binary search. At each depth OR together the midpoint comparisons gated by the current node indicators. Negate this one answer once and propagate the two signs through the node indicators to the next depth. Only the selected node matters. At a leaf the row is constant or a single positive score cut. AND each answer with its indicator and OR the results. There are a constant number of charged gates per tree node and at most one NOT per depth, including all multiplexing.

Fix inessential coordinates of $F$ to zero in every draw and OR in fresh inputs up to $N$. Earlier sensitivities remain with fresh inputs zero. Each fresh bit is essential when all others are zero. The total function is increasing, and every fresh one forces the right answer. The charged size per draw is at most

```math
tb\,e^{\sigma a X_i}
+O\left(tm^2+(t+1)(D+1)^2+2^{p+d}+p+d\right)+N
\le N^{\sigma a+o(1)}+N\le N^a
```

eventually, since $`a\gt1`$ and $`\sigma\lt1`$. This includes the $t$ sets of local weight cuts, all count tables and their ORs, the decoder and padding.

## Target recovery, including the strict margin

Restrict fresh bits to zero and put back the unused inputs as ignored wires. Any target gives a computation of $F$ with the same caps on $tm$ bits. Let its size cap be $u$, and $`Q=2^p-1`$. For a draw take the word of inputs to its NOT gates in topological order, with leading zeros up to length $p$. Let $z$ be its integer value and $y$ the output.

To test $`2z+y\ge 2l+e`$ for $`e\in\{0,1\}`$, freeze each NOT output to the complement of the corresponding bit in the comparison word for $l$. Use the frozen output for the terminal equality case when $e=1$, and one when $e=0$. Sweep backward over the frozen NOT inputs, combining with OR at comparison bit zero and AND at bit one. At the first differing bit the frozen circuit agrees with the real one on that input, since all preceding answers were right. That bit settles the test regardless of the suffix. This costs at most $u+p$ monotone gates per cut. Thus $z$ is increasing and $z+y$ counts the true odd cuts.

For deterministic targets use one circuit, list length $J=1$ and error cap $E=0$. For randomized targets use one list for the **whole** cube, chosen before looking for any block. Here is my choice.

```math
t=3Q+1,\quad v=12t(tm+1),\quad J=12tv,\quad E=(4t+1)v.
```

In $J$ independent draws the error fraction on each fixed input has mean at most $1/3$, and $`E/J=1/3+1/(12t)`$. Hoeffding and a union bound give failure probability at most $`2^{tm}\exp(-2(tm+1))\lt1`$. Fix a good list. For my list $`t(J-2E)-QJ=2tv`$. Using $9$ in place of $12$ and $`E=(3t+1)v`$ as in the pin gives $tv$. In the exact case the margin is one. The strict inequality would be lost at one fewer block with these error guarantees.

Initially set every block to zero. Keep earlier blocks at fixed no inputs, later ones at zero. Let $`S_0`$ be the sum of list ranks before varying the next block. Test

```math
\sum_{\nu=1}^{J}(z_\nu+y_\nu)\ge S_0+J-E .
```

Every yes input passes by rank monotonicity. On a passing no input at most $E$ outputs equal one. Fixing that input raises the rank sum by at least $J-2E$. All $t$ failures would raise it by more than $QJ$, impossible. A successful test computes $h$ everywhere, with all restrictions and constants shared across the list. This also covers $p=0$.

There are $`K=J(Q+1)`$ odd cuts. Counting them and implementing their circuits gives

```math
M(h)\le K(u+p)+2K^2,\qquad
\ln(u+1)\ge \sigma a X_{i+1}-o(X_i)
\ge \sigma\alpha a X_i H(N)-o(X_i).
```

Indeed $`K,p+1=N^{o(1)}`$ in the sense that each is subpolynomial. The bound forces $u$ to grow, so replacing $u+1$ by $u$ costs a vanishing log error. Since $`\sigma\alpha\gt1-\varepsilon`$ and $H(N)$ stays bounded away from zero, the desired lower bound with loss $`\varepsilon`$ holds at arbitrarily large lengths. Choose decreasing losses tending to zero and increase the starting length beyond the previous witness each time. This proves the infinitely-often statement for the original schedules.

## Verification and boundaries

**Formal coverage.** [Scale.lean](Scale.lean) proves the finite step and product bounds, terminal cubic loss, total width bound, crossing between adjacent levels and the separate integer margin for the list with multiplier $12$. These assume the indicated step inequalities, stopping test or endpoint comparisons. Lean 4.19.0 with [this Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b) reported only `propext`, `Classical.choice` and `Quot.sound` for all six declarations. Rounding, asymptotic limits, seed reductions, circuit constructions, sampling and the final diagonal choice are hand deductions. I did not rebuild either hardness premise. The pin covers only the report. Its linked code is outside this verdict.

**Finite challenges.** [controls.py](controls.py) checks 4,224 budget choices including 32 excluded by $b=1$, 1,440 child-cut comparisons, 17,684 score tuples, 145,160 decoding positions and 494 block tests. For the last test each block is a two-bit AND. Each rank counts first bits on a disjoint group of $Q$ blocks. Use output $F$ or the three outputs $`(1,F,0)`$. The no input `10` can use up one rank unit on every block except the last. These are abstract score examples for the cut test. They do not establish optimality over all recovery methods.

The 128 floating-point schedules check 183,265 steps, including alternating and size-dependent choices and both endpoints of a rounding allowance. They operate on log lengths, with the upper endpoint adding $`e^{-W_i}`$ to the unrounded next $W$. They are diagnostics. Omitting the denominator already breaks the tested one-step estimate for $`W_i=r_i=20`$.

From the checkout root, set `mathlib_project` to a project with the stated library built and run

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-growing"
python3 -B "$dir/controls.py"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$dir/Scale.lean")
```

**Prior work and priority.** [Fathi v1, Lemma 29 and Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) use a multiplicative size comparison across binary splits. Lemma 7, Theorem 9, Proposition 11 and Theorem 17 give transcript cuts and related rank and voting arguments. [Kardeş v1, Lemma 5.1 and Theorem 5.2, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives a band simulation and fixed savings from a logarithmic allowance. [Cruz, TR26-361, p. 1](https://eccc.weizmann.ac.il/report/2026/361/) states a deterministic disjoint OR extraction. [Morizumi, Theorem 2, pp. 82–83](https://www.kurims.kyoto-u.ac.jp/%7Ekyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) bounds negations via falls with random input wires. The total increasing output here has no falls. Our [earlier fixed-loss check](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) does not by itself control a length-dependent deletion. Here the length sequence determines all the branching factors before the seed, with a uniform bound on their product.

I checked the program and history indexes, semantic and public searches, academic titles, references, citations and web sources on limited negations, disjoint copies and probabilistic inversion. The index spans S2AG CS on 10 November 2026 with citing years from 2020, Crossref-to-arXiv through July 2026 and arXiv metadata through 25 December 2026. Searches included the arXiv and DOI entries for Kardeş and Jukna, the Morizumi record, the Fathi DOI and Sung–Tanaka's [one-gate comparison](https://doi.org/10.1016/S0020-0190%2801%2900264-2). I used indexed Fathi pages from the [recorded edition](https://github.com/amcnamara/research-complexity/blob/9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9/metrics/2026-12-25-circuits/documents.tsv). Live access to Fathi and Cruz was incomplete, some vector indexes were stale and recent citation records were thin or missing. Priority remains open.

**Scope for [reuse](../../../../../../OBLIGATIONS.md).** This gives the stated price at a subsequence of lengths under each premise. It does not settle a bound at every length, efficient selection of the parent, a superpolynomial price for a fixed deletion or the regime $b=1$.
