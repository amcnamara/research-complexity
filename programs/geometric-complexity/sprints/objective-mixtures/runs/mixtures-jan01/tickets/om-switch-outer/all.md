# Keeping the full list at a smaller exponential cost

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author proof conditional on the supplied comparison geometry. Use $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. Fix the [outer body](../om-switch-local/local.md) with [all retained comparisons](../om-switch-local/checks.md) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. Take $Z$ to be **all** vertices winning on a relatively open part of the mixture simplex.

**Bound.** One intermediate polytope and a single finite $`\gamma\ge1`$ satisfy

```math
    Z\subseteq Q\subseteq H,\qquad
    \gamma q-a_x\in\gamma H\quad(q\in Q,\ \text{every word }x),
    \qquad \mathrm{xc}(Q)\le 2^{2r}n^{O(1)}.                       \qquad (1)
```

The outer cost is polynomial. Consequently $`B(n)\le 2^{2r} n^{O(1)}`$, using the actual deficits throughout. For comparison a point as negative body uses at most $`\binom{3r}r=(27/4)^{r+o(r)}`$ factors by direct mixture weights. Charging a copy of $H$ for every mode $01$ subset in the [exposed-list inclusion](../../reports/2027-01-01-exposed-list.md) costs $`2^{3r}n^{O(1)}`$ before any savings. Equation (1) still leaves the polynomial question open.

The idea is to put only the **selected labels of a word** into groups by frequency. If many are selected in one sufficiently dense group, the pairs within that selection pay for every singleton there. Delete that part and check the remaining word. The lists of remaining choices vary with the retained vertex, so the lift must ensure that at any touching facet it actually checks every required choice in the corresponding list.

## 1. Inputs and charging a test

Use the [model checks](menu.md#model-and-first-adverse-tests). For any vector $y$ of pair coordinates let $`P_i(y)`$ be the incident sum divided by $r-1$ and $`M(y)`$ the total pair sum divided by $`\binom r2`$. On actual pair frequencies $w$, $`M(w)=1`$, $`p_i=P_i(w)\in[0,1]`$ and $`\sum_i p_i=r`$. Let

```math
 D_T(y)=\sum_{\{i,j\}\subseteq T}y_{ij}-\sum_{i\in T}P_i(y),
 \qquad F_T(y)=M(y)+D_T(y).
```

The second is the mode $01$ loss. Nonnegative pairs handle all other modes. We use just two properties at $`z\in Z`$.

* Every word is nonnegative on the entire normal cone $`N_z`$, by [exposed-list (1)](../../reports/2027-01-01-exposed-list.md).
* Any two points of $`N_z`$ normalized to unit infinity norm differ by at most $2/C$ in that norm, with $`C=32dU+2`$, $`U\ge(n+2)^2`$. This is the [first residual bound](menu.md#a-marked-ray-close-to-each-tight-average). Here it is needed **only for the retained vertices**. Take a strict actual exposure of $z$. Each successful endpoint slack and the added guard vanish on the entire cone by nonnegativity and linearity. Thus the same first integers apply there. No successful copy at a losing cone is required.

The premise is V4, [Black et al., Hexagon v1, 4 December 2026, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Sections 6–7](https://hexagonmath.org/pdf/2612.00451v1#page=15), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19), for the retained **zero-function** signals only. See [the regional review](../om-check-local/review.md) for the input and its separate scope.

For a linear test $`y^\top u`$, require

```math
                          q-\eta u\in H                            \qquad (2)
```

with $`\eta\gt0`$ fixed sufficiently small. This costs $2g$ inequalities for $g$ comparison maxima. At every facet of $H$ containing $q$, its normal $y$ then satisfies $`y^\top u\ge0`$. To activate a fixed test with a flag $b$ multiply its displacement by $b$. We will also use $u$ affine in variables of the lift.

To retain a vertex $z$ with particular auxiliary data it suffices that each resulting test be nonnegative on $`N_z`$. All incident inequalities hold after the shift. Each nonincident inequality is strict at $z$ and permits a sufficiently small shift. For each of the finitely many $z$ we specify one set of data. There are only finitely many tests, so a common positive $`\eta`$ works. This selects real coefficients without assuming any precision bound.

## 2. Group flags forced on every touching facet

Write $`h=\lceil\log_2 k\rceil`$. Use $k+1$ pieces indexed by $`a=0,\ldots,k`$. In a piece set $`\alpha=1+a/(4k)`$, and for $`3\le j\le h`$ put

```math
             \beta_j=\alpha\,2^{-j},\qquad \delta_j=2^{-j}/(32k).
```

In every piece require $`q\in H`$ and (2) for every coordinate unit vector. Any touching normal therefore has nonnegative coordinates and strictly positive mass. For each label $i$ and each threshold use a flag $`b_{ij}\in[0,1]`$ and two copies of (2) for the linear forms in $y$

```math
 b_{ij}\big(P_i-(\beta_j+\delta_j)M\big),\qquad
 (1-b_{ij})\big((\beta_j-\delta_j)M-P_i\big).                        \qquad (3)
```

At any touching facet both forms are nonnegative on its normal. The positive mass and gap force $`b_{ij}\in\{0,1\}`$. Require the flags to be nondecreasing in $j$. Group $3$ consists of labels already above the first threshold. Group $j$ for $`4\le j\le h`$ consists of labels first above at that step. The last group consists of labels below all thresholds. The group flags are linear differences with the obvious two endpoint cases.

**Retention.** Choose any strict actual exposure $w$ of $z$. For fixed $p_i$, at most one pair $`(a,j)`$ has $`|p_i-\beta_j|\le2\delta_j`$. At a fixed level the positions are separated by $`2^{-j}/(4k)`$, and the ranges at successive levels are disjoint even with these tolerances. There is therefore a single $a$ avoiding every such interval for all $k$ labels. Use its group flags at $w$. All enabled inequalities (3) have margin at least $`\delta_j\ge1/(64k^2)`$ at $w$ and no less at $`w/\|w\|_\infty`$. The coefficient norms in the one-norm are at most $4$ for $P_i$ and $12$ for $M$. Hence the change anywhere on the normalized cone is at most $`32/C\lt1/(64k^2)`$. These tests retain $z$.

## 3. Removing large selections

Set $`m_j=4\cdot2^j`$. Call group $3$ active. Call a group $`4\le j\le h`$ active if its size $`N_j`$ is at least $8m_j$. The last group is inactive. For each active group require (2) for $`D_T`$ on every $`m_j`$-subset of that group. For group $3$ this uses at most $`\binom{k}{32}`$ tests. At later levels with $`8m_j\gt k`$ omit all tests. Otherwise use all $`m_j`$-sets of the label list with the conjunction of the activation and group flags. The bill includes every candidate subset.

To retain $z$ with the above choice of $w$, every tested subset has expected hit count $`\mu\ge m_j2^{-j}=4`$. By nonnegative variance,

```math
             D_T(w)\ge(\mu^2-3\mu)/2\ge2 .
```

On the normalized cone the loss of margin is at most $`2(\binom{k}{2}+4k)/C\lt2`$. This proves the required signs at the whole cone. The averaging step here and below extends [the dense subset test](cone.md#2-the-cone-for-a-partition).

At a touching normal $y$ suppose a word $V$ selects a set $T$ of at least $`m_j`$ labels of an active group. Sum the inequalities for the $`m_j`$-subsets of $T$. Each singleton appears $`\binom{|T|-1}{m_j-1}`$ times, each pair $`\binom{|T|-2}{m_j-2}`$ times. The former is at least the latter. Nonnegative singleton values give $`D_T(y)\ge0`$. Then

```math
       F_V(y)= F_{V\setminus T}(y)+D_T(y)
                 +\sum_{i\in T,\ l\in V\setminus T}y_{il}
                \ \ge\ F_{V\setminus T}(y).
```

Thus only words choosing fewer than $`m_j`$ labels from each active group need their mode $01$ translations. No restriction applies inside inactive groups.

## 4. A common length for the remaining choices

For a group $B$ of size $N$ let $`Z_B`$ be its list length, equal to $2^N$ if inactive and $`\sum_{i=0}^{\min(N,m_j-1)}\binom Ni`$ if active. Let $`l_B=\lceil\log_2 Z_B\rceil`$. For the flags just chosen at any $z$, denote the total true frequency of the group by $`p(B)`$.

* The first group has $`l_B\le32\lceil\log_2(k+1)\rceil`$ by padding an ordered list of selected positions with zero.
* An active later group has $`m_j\le N/8`$. Since $`8^N Z_B\le 8^{m_j}9^N`$ by the binomial theorem, $`Z_B^8\le 2^{5N}`$ using $`9^8\le4\cdot8^8`$. Also $`p(B)\le(5/4)2^{1-j}N\le 5N/32`$. Hence $`l_B\le N-p(B)+1`$.
* For an inactive intermediate group, $`p(B)\le (5/4)2^{1-j}8m_j=80`$. Thus $`l_B\le N-p(B)+80`$. For the last group use $`p(B)\le (5/4)k2^{-h}\le5/4`$.

The total of $N-p(B)$ is $k-r=2r$, and each term is nonnegative. In every piece impose the length bound

```math
               \sum_B l_B\le b_*:=2r+120\lceil\log_2(2k)\rceil.       \qquad (4)
```

It keeps all our witnesses. The number of tests in section 3 fits the same cost order. Indeed for $`m_j\le k/8`$ the same binomial estimate including size $`m_j`$ gives at most $`2^{5k/8}\le2^{2r}`$ sets per level.

## 5. Sharing the slots across different group sizes

Use $`2^{b_*}`$ slots in each piece, indexed by fixed bit strings of length $`b_*`$. Given an integral grouping satisfying (4), use successive intervals of lengths $`l_B`$ in the fixed order of groups. The substring on such an interval indexes one entry of the list for that group size in increasing cardinality and lexicographic order within each cardinality. The entries are subsets of **positions** inside the group, with labels in natural order. A code past the end of a list gives the empty subset of that group. Zero-length intervals cause no ambiguity. Ignore leftover bits. Every allowed word appears, since its individual positions fit in the respective intervals. Use (2) for its direct mode $01$ vector in that slot.

Here is the lift accounting for the dependence of these calls on the flags. It is enough that the variables have the specified meanings when the flags are integral, and that such values are feasible then.

1. Counts of labels in each group, successive counts for the ranks inside a group, lengths and offsets have polynomial ranges. Use unit-vector indicators for each such finite value. Each addition, lookup or comparison on a bounded number of these fields is the convex hull of its finite table, with nonnegative weights summing to one and marginal equations. At fixed unit inputs the output is forced. This includes the active-group tests and the offsets for (4). Addition can saturate at $`b_*+1`$ with that final value forbidden.
2. Conjunctions and products of two flags use $`0\le v\le a,b`$ and $`v\ge a+b-1`$. This handles the conditional subset tests of section 3.
3. For a **fixed slot** and group, its membership indicator for each label is a fixed table of group size, offset, label membership and within-group rank. The size determines the interval length. The slot bits are constants. For irrelevant out-of-range indices use the empty choice. There are polynomially many entries per table. Membership in the union is the sum across disjoint groups, constrained between zero and one. Use pair products as above for the [direct quadratic vector](menu.md#model-and-first-adverse-tests) in (2).

Each slot therefore costs polynomially many inequalities, including the outer lift. There is no disjunction over simultaneous choices of group sizes. At any touching facet the flags are binary by (3), so all required translations are present there. If no facet touches, fractional data are harmless.

Take the convex hull over the $k+1$ pieces with nonnegative weights summing to one and homogenized systems, omitting empty pieces. The images lie in $H$, so zero weights contribute zero projected points even if some fibers are unbounded. All charged systems together cost at most $`2^{2r}n^{O(1)}`$. The chosen data at each $z$ obey every test by the preceding cone estimates and nonnegative word signs. Hence one common $`\eta`$ keeps all of $Z$.

Conversely each piece avoids every marked facet. At a contact the slot tests give the reduced word inequalities, the deletion argument gives every mode $01$ inequality, and the pair tests give the rest. This contradicts a mark. A convex hull preserves avoidance. Finiteness and compactness now give one $`\gamma`$ by the [marked-facet argument](gates.md). This covers **all** extra points. Equality of support on actual mixtures follows from retaining $Z$. Fixed preimages of all translated sums in the scaled outer lift give one dictionary of width at most $2g$ by [the price identity](prefixes.md#what-the-lift-retains), including all ties and losers. This proves (1). There is no change to the one-way transfer or the limitation to one fixed order in the [model checks](menu.md#model-and-first-adverse-tests).

## Verification and first gap

[Exact controls](all_rows.py) check 18,432 small word slots, 1,058 dense inequalities on a 1,536-label law with two active groups and 384 missing labels, and a boundary law with a marginal exactly on the unshifted threshold. Separate indexing fixtures check 824 distinct grouped choices and 476 unused codes. [Lean](All.lean) verifies positive mass, the forced binary flag, margin transfer, the variance step, deletion and the binomial discount given the elementary weighted sum bound. Six reports used only `propext`, `Classical.choice` and `Quot.sound`. The cone input, binning, lifts and assembly remain hand arguments. These fixtures do not implement V4. The [prior comparison](checks.md#related-work) applies. Independent review and priority are open.

The last unrestricted group can itself contain $2r$ labels at a pure mask. Paying every subset there is exponential even though [other tests](cone.md) already handle all pure rows. The [sign-cover obstruction](menu.md) concerns one common family of directions. Here the list changes with the vertex and the flag choices, and any alternative lift may change it again. The unresolved step is a polynomial price for that remaining freedom, or a lower bound on **all** the [admissible gate-face polytopes](gates.md#1-exact-cost-on-gate-choices).

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/all_rows.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/All.lean")
```
