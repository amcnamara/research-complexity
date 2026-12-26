# Separate budgets and the information in a blind prefix

MIX · cr-prefix · rep-dec25 · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

## Model and notation

At $n$ sites let $`p_i\in[0,n^{-1/2}]`$ sum to one. The unknown damping and efficiency are $`\gamma_i\in[1,2]`$ and $`\eta_i\in[1/2,3/4]`$. The response probability for a fresh independent bit at one site is

```math
 q_t=\eta(1-Z(t))/2,\qquad
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\quad Z'(0)=0.
```

Observe both counts of any chosen bipartition for one charge of the integer duration $`1\le t\le T`$. Allow feedback, stopping, free independent coins, computation and storage. At a stopping time chosen without the partition, the experimenter learns one balanced partition of the sites into $d$ cells, sizes differing by at most one. Given the input, it is independent of the experiment randomness. For **each** input and partition, all unions must be answered simultaneously to additive tolerance $`\varepsilon`$ with probability at least $`2/3`$.

Write $x,y$ for upper bounds on the two worst expected durations, respectively before and after disclosure. Their suprema may be attained on different inputs. Let $`Y(x)`$ be the infimum of the second cost at first budget $x$. Use sufficiently large $n$, integers $`d=10j`$, $`1\le j\le n/40960`$, $`24\ln n\le T\le n`$ and $`0\lt\varepsilon\le1/4096`$. Set

```math
 u=\varepsilon/n,\quad z=Tu,\quad r=d/n,\quad
 B=\frac{d}{T^2u^3},\quad H=Bz=\frac{d}{Tu^2},\quad L=Br,\quad H^2=Bd/u .
```

The [blind review](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` prices blind acquisition at order $B$. We show here that for some absolute $`c,c'\gt0`$,

```math
 0\le x\le c B \quad\Longrightarrow\quad
 Y(x)\ge c'\max\{L,H^2/(H+x)\}. \qquad (1)
```

## What survives the fixed-error test

The [supervisor argument](../../reports/2026-12-26-043558-disclosure.md) at `ff7efeac1650a2ff5dcf333f3ad51e184febea98` uses a common swap construction and two quotas. The physical proof files at its cited `4a32dbcc658e3f8cb0e56c36ed619ee987e60cbd` agree with those at `f811b73867047803d167a13f3fec04392fc4fefd` checked by [cr-timing](../cr-timing/review.md) at `ad669091d733719af0f0b925e857553f11587bcf`. I previously developed cr-early and cr-tolerance. This is a continuation, without independent review status.

* In the fixed-error [upper construction](../cr-early/acquisition.md#longer-durations), the screen length $M$ may indeed increase. The bound on its probability ratio uses concavity for every $M$, the ideal variance decreases, and the expected number of hits is at most $`C M`$. The common weight ceiling is $`O_\varepsilon(n(1+n/M)/T^2)`$. The variance calculation before substituting the original $M$ gives the asserted allocation. It leaves constants depending on tolerance and uses a long second difference with a small transient. The [negative difference example](../cr-tolerance/README.md#proof-map) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1` prevents a uniform relative-signal argument at every mass.
* The swap identity needs a genuinely blind channel. Even one early swap lets a hypothetical channel output the logical bit, independent of physical orientation. Replacing **all** swaps at once would also lose the single-orientation information price. Below I condition carefully, recompute both charges using $u$, and remove the blind quota by using the entire transcript to control selection. The number of physical positions remains of order $n$ as the active mass shrinks.

## The same hidden variables through disclosure

Use $`g=d/2`$ pairs of cells, $`b=\lfloor n/(18d)\rfloor`$ physical pairs of nine-site blocks per cell pair, and $`a=4096\varepsilon`$. In each physical block let a uniform five-subset be distinguished, independently over blocks. Denote all assignments by $S$. Use damping $`3/2`$ and these types in units of $`a/(99db)`$ for mass.

| Type | Distinguished mass and efficiency | Remaining mass and efficiency |
|---|---|---|
| A | $`(12,1/2)`$ | $`(10,3/4)`$ |
| B | $`(10,3/5)`$ | $`(12,5/8)`$ |

Independent fair logical signs $`\sigma_j`$ specify which cell gets type A in pair $j$. Independent fair swaps $`W_{jl}`$ allocate the two physical blocks in pair $`(j,l)`$ to the two cells. Physical orientations are $`\xi_{jl}=\sigma_j\oplus W_{jl}`$. All signs, swaps and assignments are initially independent. The remaining sites, at least half in total, share $`1-a`$ uniformly with fixed nuisance parameters and fill the balanced cells in a fixed order. The construction meets the cap for large $n$. The partition discloses $W$, while the groups of sites belonging to each pair of cells are fixed even before disclosure. Reveal filler counts separately as a strengthening.

At duration $t$ put $`v=tu`$. Active probabilities have order $v$ and are bounded by $`1/2`$. Constants here absorb 4096. Reversal at fixed $S$ preserves $`\eta p`$ at each site, so each probability changes by $`O(v^2)`$. In each block the sums of efficiencies at each mass agree across types, giving equal expected block counts for every duration. These are the [scaled physical estimates](../cr-tolerance/threshold.md#uniform-obstruction). For a pool let $k$ be its active size, $`k_j`$ the portion in pair $j$ and $`w_j=k_j/k`$. Omit zero denominators and zero contributions. The [count argument](../cr-early/converse.md#the-cost-of-one-and-two-deletions) gives the following facts.

1. Replacing one physical orientation costs $`O(v^3/k)`$ in pool KL divergence. Replacing the distinguished subset of a single block at fixed orientation costs $`O(v/k)`$. Indeed a single change $`\Delta`$ has chi-square cost $`O(\Delta^2/(kv))`$ by one deletion. The second replacement has $`\Delta=O(v)`$. At most 18 positions change, so telescoping with either endpoint denominator costs an absolute constant by bounded bit likelihood ratios.
2. Write $`h^2(P,Q)=\sum(\sqrt P-\sqrt Q)^2`$. For flipping $`\sigma_j`$ at fixed $S,W$ the two bounds on a pool are

```math
 h^2\le C v^3 k_j^2/k,\qquad
 h^2\le C v^3 w_j(1+V_j^2/k_j).
```

Here $`V_j`$ sums scores $4$ on distinguished and $`-5`$ on other active positions of pair $j$ in this pool, negated in its second cell. The mean change is bounded by $`Cv^2 |V_j|`$. Subtracting one anchor derivative in the count polynomial leaves a second-deletion remainder of squared norm $`O(v^4w_j^2)`$, absorbed in the second bound. The two pools are conditionally independent.

## Blind charge

Let $X$ contain the random tape and entire blind prefix including its stopping decision. Given $S$, the channel to $X$ depends on the hidden variables only through $`\xi`$. In nats,

```math
 \begin{aligned}
 I(\sigma_j;X\mid W,S,\sigma_{-j})
 &\le I(\sigma_j,W_j;X\mid W_{-j},S,\sigma_{-j})\\[0pt]
 &= I(\xi_j;X\mid \xi_{-j},S).
 \end{aligned}
```

The inequality adds the information about $`W_j`$. For the equality, the other signs and swaps determine the other orientations, the new orientations are independent fair bits, and only orientations enter the likelihood. Expand $`\xi_j`$ one bit at a time and supply all remaining bits by independence. The sum over $j$ is at most the sum of single-orientation informations conditional on all the others and $S$.

Compare each orientation with an independent replacement using convexity in the reference law. The sequential KL chain rule runs under the original history, so the costs can be added at the same chosen masks. At most $k$ orientations touch a pool. The first replacement bound therefore costs $`O(v^3)`$ per shot in total. Thus the information sum is at most $`CT^2u^3 x`$.

Compare two experiments differing by a uniform sign reversal, averaged over signs. Include $`W,S`$ and all other signs in the comparison only. For fair alternatives $`h^2`$ is at most four times their information by the triangle inequality through their mixture and $`h^2\le {\rm KL}`$. The average squared distance through disclosure is therefore at most $`Cx/B`$. This includes all data taken before disclosure even when the stopping decision is adaptive.

## One quota on the additional duration

Beyond the prefix telescope the loss of Hellinger affinity on the policy tree. For fixed $`S,W`$ and the tape, at every common history the same masks and durations apply at both endpoints. The geometric mean of the history probabilities is bounded by their arithmetic mean. On averaging, relabeling the flipped sign gives the same bound for either endpoint.

First use $`\sum_j k_j^2/k\le18b\le n/d`$ and average over $j$. The first squared-distance bound gives

```math
 \overline h^2\le C(x/B+y/L). \qquad (2)
```

For the other bound, fix signs and swaps. Let $A$ be the complete observable record including the tape **without** $S$. Independent block replacement as before, now with the second KL price and at most $k$ affected blocks per pool, gives

```math
 I(S;A)\le C u(x+y).
```

In particular, prefix observations can inform later selection. Use only the following truncation. For comparison $j$ keep the prefix and all additional shots up to but excluding the first shot whose addition would exceed total **post-disclosure** charge $R$ for $j$. Charge $`t w_j`$ per pool. This is predictable and the charges sum over all $j$ to at most twice the additional duration. Dropping remaining affinity at the first excess costs at most $`4y/(gR)`$ in average squared distance.

Use the [full-record estimate](../cr-timing/lower.md#adaptive-choice-with-a-single-information-budget) on the untruncated record. For fixed record and swaps, a fresh prior draw of $`S_j`$ yields independent centered block contributions to each kept score, with squared ranges summing to $`O(k_j)`$. Hoeffding gives a bounded exponential moment for $`V_j^2/(Ck_j)`$. The posterior expectation of $`1+V_j^2/k_j`$ is bounded by a constant times one plus the posterior divergence of $`S_j`$ from its prior. Multiply by the kept charges, at most $R$ per pair. The sum of expected posterior divergences is at most $`I(S;A)`$ by initial independence. This argument fixes the record when applying the prior tail bound, including which occurrences were kept. It never supplies the assignments to the measurement policy.

The second squared-distance bound and $`v^3\le T^2u^3 t`$ give

```math
 \overline h^2\le Cx/B+\frac{4y}{gR}
       +C T^2u^3R\big(1+u(x+y)/g\big).
```

Use $`R=Ky/g`$ for fixed large $K$ if $`y\gt0`$. If $`y=0`$ only the prefix remains. Thus

```math
 \overline h^2\le 4/K+C_K\left(x/B+y/B+y(x+y)/H^2\right). \qquad (3)
```

All estimates can first be applied at a deterministic shot horizon, padding after either stop. During a truncated prefix disclose the swaps at the horizon for comparison. The assignment estimate uses the corresponding full record through that horizon. Finite expected duration gives almost sure termination and convergence of the truncated comparison by coupling. Including a continuous independent tape amounts to integrating the conditional comparisons.

## Testing and the two suprema

At Hamming fraction $f$ the cell vectors are $`af/99`$ apart in TV, from block totals 100 and 98. Closest-list decoding in maximum union error would have expected sign error fraction at most $`1/3+198\varepsilon/a\lt7/16`$. If $`\overline h^2\le1/64`$, mean neighbor TV is at most $`1/8`$, forcing error at least $`7/16`$ by binary testing even with the comparison side information. Consequently for large enough fixed $K$ and small enough $`x/B`$, (2) requires $`y\ge c'L`$ and (3) requires $`y(d/u+x+y)\ge c'H^2`$. Since $`d/u\le H`$, splitting at $`y=H`$ gives (1).

Every expectation here used a prefix cost at most $x$ and a further cost at most $y$ on the same experiment. None required a conditional guarantee at each possible prefix or a common maximizing input.
