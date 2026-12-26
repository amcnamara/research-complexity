# Matching a universal interval guarantee to the lower schedules

Use the targets, binary gates, exactness, size hypothesis and logs of [the budget comparison](budgets.md). Capital $N$ always counts the graph bits on which the **lower** theorem acts. For native HC, $`N=n=\binom v2`$. For K3, $`N=Q=\binom{\lfloor\sqrt{n/8}\rfloor}2`$. Both comparisons are on the original $n$ inputs. A small circuit for one function at a different length needs a restriction before it can enter either row.

**For BAND.** Test the actual rounded count against the capacity below. A growing saving and a match to the lower bound are different decisions. The old and new lower witnesses, even at logarithmic band width, do not by themselves exclude simulations achieving **every fixed margin with a different polynomial for each margin**.

## Which integer to compare

Write $`r=\lfloor\log N\rfloor`$, $`s=\lfloor\log r\rfloor`$ and $`h(N)=r-s`$. The [lower team's opening report](https://github.com/amcnamara/research-complexity/blob/c38d91549e678574373b0ba6d9a93d47dd9224eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-095217-startup.md) gives the same root comparison to the external Lean theorem as [our first table](budgets.md). For a fixed eventual total size $`n^B`$, put $`q_t=h(N)-t`$. Keep the following choices of integer $t$ separate.

| Lower input | Loss $t$ giving an **excluded** budget | Scope |
|---|---|---|
| Artsemyeu, `halfClique_negations` | $`D_{B+1}+1`$ | Both targets, constant gates absorbed, existence of the constant only |
| [Native panel calculation, (1)](https://github.com/amcnamara/research-complexity/blob/93befbf9a8b9a266f076c9021e3482284191a891/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md) | $`t_E=\lceil\log(C(E+1))\rceil`$, $`C=2048c_*`$ | Conditional on the posted deterministic proof and its sparse seed (3) with constant $`c_*`$. Use $E=B$ for native HC and $E=B+1$ for K3. Constants free in this proof |
| Either lower input | Any single integer $`t=g(N)\to\infty`$ with $`g(N)\le h(N)`$ eventually | Each fixed degree is excluded eventually, with onset depending on it |

**Ambient row.** The [other team's synthesis and Lean specialization](https://github.com/amcnamara/research-complexity/blob/533d860dced24293b086eba38cea5f084440c972/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md) also use $`h(n)-g(n)`$ on both families. Indeed $`0\le h(n)-h(Q)\le5`$ eventually by $`Q\le n\le32Q`$ and monotonicity of the integer function $`r-\lfloor\log r\rfloor`$. The bounded change is absorbed by any diverging loss. To use **exact** capacities at fixed loss, replace $t$ by $`t-h(n)+h(N)`$ in the edge formula for an ambient budget $`h(n)-t`$. With $`s_n=\lfloor\log\lfloor\log n\rfloor\rfloor`$ and their $`g(n)=1+\lfloor\log(s_n+1)\rfloor`$, the original $`\lceil\log n\rceil-1`$ upper misses their common lower by exactly $`s_n+\lfloor\log(s_n+1)\rfloor+\mathbf1[n\text{ is not a power of two}]`$. At fixed saving $c$ and charged length $P$, subtract $`c-1+\lceil\log n\rceil-\lceil\log P\rceil`$ from that gap. It still diverges.

In the panel row the budget already excludes the endpoint, so **do not subtract another one**. In detail, $`n^B\le Q^{B+1}`$ eventually in the restricted K3 row. If size at most $`n^B`$ and at most $`h(N)-t`$ NOTs coexist on infinitely many matched lengths for a fixed integer $t$, the panel input forces

```math
t\lt t_E\quad\Longleftrightarrow\quad 2^t\lt C(E+1). \qquad (1)
```

This is an exponential lower requirement on the **degree as a function of the margin**. It does not supply such circuits. In particular there is no license to choose $t$ after seeing the lower constant for one degree, then use an upper implication with a new degree and keep the old constant.

## Where the slots actually fall

Write $`T_v=\binom v2`$. K3 at $`8v^2`$ has root HC on $v$ vertices but is never itself at a positive triangular length. In fact for every $`v\ge1`$,

```math
T_{4v}\lt 8v^2\lt T_{4v+1}\le T_{4v+4}\lt8(v+1)^2\le T_{4v+5}.
```

Thus each plateau for root $v$ contains exactly four triangular lengths. At $`n=T_{4v+1}`$ one may test both families, keeping native HC on $`4v+1`$ vertices separate from root HC on $v$. An arbitrary infinite subsequence of K3 lengths need not contain a triangular length at all. Each such K3 length still projects to its own root.

For fixed margin $t$ and sufficiently large $n$, the slot capacity is $`S_t(N)=2^{h(N)-t}`$. For a total of $P$ weights charged in uniform blocks of at most $d$ layers, the exact test is

```math
\lceil\log\lceil P/d\rceil\rceil\le q_t
\quad\Longleftrightarrow\quad d\ge\lceil P/S_t(N)\rceil. \qquad (2)
```

For [BAND's profile, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/c4ea6f4b5601b35e86fb0e59b7cf1751e2eb10cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/profile.md) replace the inner ceiling count by $`K=e+\sum_i\lceil L_i/d_i\rceil`$, including all interruptions, and test $`K\le S_t(N)`$. In both tests choose the degree after charging selectors and certificates. This compares a sufficient upper implementation to an excluded budget, without asserting optimality for redesigned circuits.

Here is the effect of rounding even when the lengths on the two sides are synchronized. Put $`\kappa=1`$ for native HC and $`\kappa=16`$ for K3. On common triangular ambient lengths the following extremes hold, **attained in the limit on the same two sequences for both targets**.

```math
\liminf\frac{S_t(N)\log n}{n}=\frac{2^{-t-1}}{\kappa},
\qquad
\limsup\frac{S_t(N)\log n}{n}=\frac{2^{1-t}}{\kappa}. \qquad (3)
```

Indeed, factor the expression as $`2^{-t}(N/n)(2^r/N)(\log n/2^s)`$. The second factor tends to $`1/\kappa`$, the third is in $`(1/2,1]`$ and the last differs by $o(1)$ from a number in $`[1,2)`$. For $`z=2^i`$ choose $v$ least with $`T_v`$ at least the displayed target, then set $`n=T_{4v+1}`$.

| Limit | Target for $`T_v`$ | $`\lfloor\log T_v\rfloor`$ | $`\lfloor\log n\rfloor`$ |
|---|---|---|---|
| Low capacity | $`2^{z+1}(1-1/z)`$ | $z$ | $z+4$ |
| High capacity | $`2^{2z-5}(1+1/z)`$ | $2z-5$ | $2z-1$ |

The relative rounding from consecutive triangular numbers is $`O(1/v)=o(1/z)`$, as is the relative correction from $`n=16T_v+10v`$. The indicated floors therefore hold for all large $i$. Both inner log floors $s$ equal $i$. This realizes all required limits. Compare the unrestricted-length [margin calculation](https://github.com/amcnamara/research-complexity/blob/8e48723c868a4b07c5624e113a88686a3a46414c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md). Here the root length is tied to the triangular ambient one.

**Profile consequence.** Suppose all $n$ positive weights are counted, $`d/\log n\to\lambda\gt0`$, and $e$ singleton exceptions satisfy $`e\log n/n\to\eta`$ finite. BAND's best and worst counts, normalized by $`\log n/n`$, tend respectively to $`\eta+1/\lambda`$ and $`2\eta+1/\lambda`$. In the worst placement there are eventually $`e+1`$ runs available. Thus even the worst placement reaches $`q_t`$ infinitely often if its limit lies strictly below the upper extreme in (3), assuming the profile at all large lengths. Even the best placement eventually misses if its limit lies strictly above that extreme. For an all-length guarantee use the lower extreme instead. Equality requires the finite test. A concrete arithmetic control at capacity eight uses four singleton exceptions and sixteen ordinary weights of width four. One run pays eight slots in total. Runs of lengths $`1,1,1,1,12`$ pay eleven. The savings differ by one NOT. These are counts only.

For example, for a full uniform cover without exceptions, the high-capacity subsequence needs width asymptotic to $`\kappa 2^{t-1}\log n`$. Charging just $`P=n-\binom{\lceil v/2\rceil}2+1`$ on native HC with $v$ native vertices scales this by $`3/4`$ in the limit. For K3, use the exact active $p$ from [the comparison](budgets.md) if the profile was built on active weights. There is no justification for deleting ignored coordinates from a profile charged on full weights.
