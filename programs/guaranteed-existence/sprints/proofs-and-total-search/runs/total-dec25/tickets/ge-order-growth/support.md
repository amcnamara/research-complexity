# Support, uniform dilution and a seven-vertex control

These refinements use the notation of [the candidate theorem](growth.md) at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145`. They do not change its hypotheses. There is a useful improvement to the estimate for **every** refinement which works independently of the rank construction.

## A placement estimate without an exponential in the block size

Suppose the minimum-free block has mass one, every subcube has absolute mass at most $K$, and a refinement of a cycle $T$ has zero mass whenever its graph is covered by $T$ plus fewer than $r$ more vertices. Use $r\ge1$ and $n\ge m\gt 3$. The estimate below also allows dependence between the internal edges. For the rank construction $r=s-3$, since then the whole cover has size at most $s-1$ in the vanishing case.

Condition on placing $T$ inside the block, at probability $`C_m/C_n`$. Put $p=(m-3)/(n-3)$. Let $h$ count selected vertices among the $2q$ endpoints of the maximal matching on outsiders from [§3](growth.md#3-an-exact-estimate-for-every-refinement-after-placement). If $h\lt r$, the cancellation hypothesis applies after fixing **all** labels in the block and the whole tail order. At least $q-h$ disjoint pairs are wholly in the tail. Orientations imposed on those pairs have probability at most $`2^{h-q}`$, conditional on the block alone. Thus the absolute column mass is at most

```math
\frac{C_m}{C_n}K\,\mathbb E[1_{\{h\ge r\}}2^{h-q}].
```

For $5p\le1$, take $z=1/(5p)$. For any $a\ge1$,

```math
\mathbb E[a^h]
=\mathbb E\prod_{i=1}^{2q}(1+(a-1)1_{\{i\text{ selected}\}})
\le(1+(a-1)p)^{2q}.
```

Indeed a specified subset of $j$ endpoints is selected with probability at most $`p^j`$ by sampling without replacement. The product has nonnegative coefficients. Using $a=2z$ gives

```math
\mathbb E[1_{\{h\ge r\}}2^{h-q}]
\le z^{-r}2^{-q}(1+(2z-1)p)^{2q}
\le (5p)^r(49/50)^q .
```

For larger $p$ use the trivial estimate $K$ conditional on placing $T$. The uniform bound, including both regimes, is

```math
|Y(W)|\le \frac{C_m}{C_n}K
\min\left\{1,\left(\frac{5(m-3)}{n-3}\right)^r\right\}.
\qquad (4)
```

The expectation estimates the cost of the tail comparisons **after** conditioning, even for contradictory comparison patterns or comparisons forcing the entire front of the tail. Incoming and outgoing edges incident to $T$ are covered by $T$ itself. In particular no tail probability is being multiplied by an unconditional estimate of the internal sign.

## Where the growth occurs

For the rank construction choose

```math
L=\log_2 n,\qquad
m=2^d,\qquad
\frac{L}{2(\log_2 L)^2}\lt m\le\frac{L}{(\log_2 L)^2},
\qquad
s=d-\lceil\log_2(2d+1)\rceil .
```

All tournaments carrying either sign consist of a leading $m$-set beating a transitive complement. Thus every nontrivial strongly connected component is inside those $m$ labels. The block itself need not be strongly connected. The number of labeled support points before coalescing is bounded by $`\binom nm (n-m)! 2^{\binom m2}`$. The mass normalization uses $`K=(m+1)(2m)^{2m}`$ in (4), even for placements admitting several component types. Rescale $Y$ by the reciprocal of the right side of (4) to obtain the actual dual witness with unit column budget and objective $`n^{s-o(1)}`$ or more. Indeed $`m\log_2 m+s\log_2 m=o(L)`$.

There is a direct lower check on the leading size. On the block, each event specifying an entire leading component of size $3\le j\le s-1$ is a cycle column covered by those $j$ vertices. Fix all its internal edges and all its edges to the complement. Strong connectivity provides a triangle. Its mass under $\nu$ is zero. These events are disjoint, and a singleton leading component is excluded. Thus the total signed mass with leading size at least $s$ is one, also after placement. This does not require pointwise vanishing on the smaller components.

For a comparison specific to the **negative** support, take the [supervisor's cap bound](../../reports/2026-12-26-045058-alignment.md) at `f5b25547eb243e567ed0d1bbbce418c5236b0db3` as a separate candidate. Under a cap $k=s$ on all components of negative inputs, its formula with $t=s-1$ gives at most

```math
n^{s-1} 2^{O(s^2)}=n^{s-1+o(1)}
```

for these parameters. The explicit dependence on $s$ matters here. Thus, **conditional on that bound**, some negative input has a component of size at least $s+1$ for all sufficiently large $n$. The lower construction is independent of this comparison. Even using only the earlier [leading-component bound](../ge-order-components/boundary.md#leading-component-alone), a cap $k=s-4$ on negative leading components would give at most $`n^{s-1+o(1)}`$. The two comparisons concern different caps. Neither identifies the exact maximum size attained within the block.

## A separate small example

The table in [seven.py](seven.py) gives 59 signed integer weights summing to one. Each template is a tournament on seven vertices and is relabeled uniformly. No vertex wins six comparisons. The sum of the absolute weights is 757, so $K=757$ suffices. The table was found by generating candidate masks by adjoining one vertex at a time, retaining representatives by sorted scores and cycle incidence counts up to rotation, and solving for a dependence between incidence counts with nonzero total. That search need not list all types. The verification uses only the explicit table.

For one fixed directed triangle, record the entire ordered four-by-three matrix of wins by the remaining vertices against the triangle. Summing the unnormalized weights over all relabelings gives zero at each of the $`2^{12}`$ matrices. The check visits $59\cdot 7!=297360$ relabelings and sees 3,187 different matrices on the specified cycle. All remaining matrices have empty fibers. Symmetry gives this calculation for every directed triangle. Any refinement whose fixed edges all meet $T$ is a disjoint union of such events. This proves exactly the hypothesis of (4) for $r=1$.

Consequently the original dual objective with all components of size at most seven is at least

```math
\frac{C_n}{70\cdot757}\max\{1,(n-3)/20\},
\qquad n\ge 7 .
```

This supplies a fourth power at a fixed cap without using the rank or Fourier steps. It leaves the optimal fixed-cap exponents open. Run `python3 -B seven.py` in this directory for the finite table proof. The transfer to arbitrary $n$ is the hand argument above.
