# Charging residual mass with many allowed images

**Density · candidate hand proof.** In the full parity model, suppose a seed has no false acceptances and conditional false rejection $`\alpha\le m^{-3}`$ on uniform distinct lists. I get near-quadratic width with a new sufficient condition on **how many distinct images survive a common prefix**. In particular, it suffices that the total number of correctly accepted images at this seed is at most $`m^3/w^{12}`$, with arbitrary geometry of those images, arbitrary adaptive affine queries of depth $`r=2w-1`$ and an unrestricted decoder. The cap $`2^{w^4}`$ in the question is substantially larger.

The [local calculation](shared.md) bounds a sum over coordinates on one restricted domain. Here the sum is used *before* the common image has been isolated. It forces progress into minority branches. Several branches may charge the same error. Sampling limits the sum of these charges, even for an error that would otherwise lie on every branch.

## Parameters and hypotheses

Use $`m=2^w`$, $`r=2w-1`$, the uniform law $U$ on ordered lists, the distinct event $D$ and the accepted set $`A\subseteq D`$. Write $`W\ge1`$ for the number of different nonaffine outputs modulo complements. Work with one representative per class. Assume a common prefix of depth at most $`h_0`$ in affine queries supplies all affine outputs. Their joint rank is at most $`w^4+2`$ in the ticket, by [the affine image count](paths.md). Further observations in this prefix can be chosen adaptively. On each resulting affine cell suppose the correctly accepted images have at most $K_0$ different patterns on the representatives.

Let $`k\ge0`$ be the available number of minority steps, $`q\ge1`$ an integer, and $`0\lt\tau\lt1/2`$ such that

```math
K_0\tau^k\le q,\qquad
h=h_0+r\left(\left\lceil\frac{\ln(\max(1,K_0))}{\tau}\right\rceil+
k(q+1)+2q\right),\qquad
m-4rh\ge m/2\ge 2.
```

Put $`R=\binom{m-4rh}{2}`$, $`c_r=\binom{2r}2`$ and $`\Lambda=1+W/(q+1)`$. Then

```math
\boxed{\qquad
W c_r/R\ge1/4\quad\text{or}\quad
1\le 10\cdot 8^k\alpha\,\Lambda^{k+1}.
\qquad}\qquad (13)
```

There is no assumption about accepted patterns of other seeds.

## What is charged on a cell

For each cell $C$ use the **unconditional** masses $`d(C)=U(C\cap D)`$ and $`e(C)=U(C\cap(D\setminus A))`$. Suppose $`Wc_r/R\lt1/4`$. Whenever a pattern $y$ is accepted in $C$, let $`s_y(x)`$ be the number of representative coordinates of $x$ disagreeing with $y$. All collisions in $C$ must disagree somewhere. This holds since the common affine outputs are fixed and the decoder sees no other input.

On **any** affine subcell $`C'\subseteq C`$ of total codimension at most $h$, (6) with the individual fire terms retained gives

```math
\int_{C'\cap D} s_y(x)\,dU(x)\ \ge\ d(C')/8 .\qquad (14)
```

Indeed, after fixing the exceptional positions of the prefix with distinct labels, at least half the planted mass has exactly one collision. The cost of exceptional leaves over all $W$ tests is below $`1/4`$. On the other leaves the clean distinct mass is at least half the clean planted mass. Summing the actual fire probabilities counts disagreements, including disagreements by other accepted images. The proof uses only rejection of every collision with the fixed pattern, so $y$ need not still occur in $`C'`$. This is where control of the accepted images enters.

## Reach a small set of remaining patterns

At each cell recompute the set of **different patterns** still realized by accepted inputs there. Keep a cell with at most $q$ patterns for the final step. While there are more, expose any coordinate with at least a $`\tau`$ fraction of those patterns on each side, using its parity tree. Keep every branch, including branches with no accepted lists. These are disjoint refinements, costing at most $r$ each. A continuing branch keeps at most a $`1-\tau`$ fraction of the patterns. Hence at most $`\lceil\ln(\max(1,K_0))/\tau\rceil`$ balanced exposures are needed on any path, even interspersed with steps that reduce the count further. If a step empties the set, the count before that last balanced exposure exceeded $q$, so the same bound applies.

When no such coordinate exists and more than $q$ patterns remain, form the coordinatewise majority string $y$ of the remaining patterns. A disagreement at **any one** coordinate leaves fewer than a $`\tau`$ fraction of the patterns. The majority string itself need not be present.

Use the following branching rule, which is just part of the counting proof.

1. Sample $q$ representative indices independently and uniformly with replacement. Expose them in order until the first disagreement with $y$. If one occurs, keep its path cell once.
2. On every cell with no sampled disagreement, separately try every coordinate. For each, keep the path cells where it disagrees. A point with many disagreements can be retained many times.

One step costs at most $`r(q+1)`$ on any retained path. Its children all shrink the pattern count by a factor at most $`\tau`$. After $k$ steps there are at most $q$ patterns. Already small cells are carried forward once without further queries until the final step.

For a point with $`s=s_y(x)`$, the expected number of copies is

```math
1-(1-s/W)^q+s(1-s/W)^q\le 1+W/(q+1)=\Lambda .
```

The bound follows by considering exactly one disagreement among $`q+1`$ independent samples. It applies even to an error.

For any fixed sample, the children's **total distinct mass**, counting copies, is at least $`d(C)/8-e(C)`$. If $y$ is present, every distinct point reaching a sampled disagreement contributes once. On each all-agreement cell, (14) lower-bounds the remaining contribution by one eighth of its distinct mass. If $y$ is absent, every accepted point disagrees somewhere and contributes at least once. These two cases justify the stated bound without any assumption on the likelihood of the majority string.

## From the mass recurrence to width

Write $`D_j,E_j`$ for the expected sums of $d,e$ over cells after $j$ steps, with balanced refinements at will. Initial values are $`D_0=p=U(D)`$ and $`E_0=p\alpha`$. The conditional inequalities just proved give

```math
E_{j+1}\le\Lambda E_j,\qquad D_{j+1}\ge D_j/8-E_j .
```

Thus $`E_k\le p\alpha\Lambda^k`$ and $`D_k\ge 8^{-k}p-2p\alpha\Lambda^k`$, by summing the geometric loss with ratio at most $`1/8`$.

In each final cell distinguish its at most $q$ patterns using at most $`q-1`$ further output probes. Pick any coordinate separating two remaining patterns, follow all paths, and keep going until at most one remains. This fits in the first of the two final budgets of $q$ probes. If no pattern remains, $`d=e`$. Otherwise, compare with the sole pattern $y$ on $q$ sampled positions. For every fixed sample all accepted inputs pass. On the passing cells apply (14) again. Only errors can contribute disagreements. After averaging over samples, each error contributes at most $`W/(q+1)`$ disagreements, giving $`(d-e)/8\le (W/(q+1))e`$ on the cell before sampling. In both cases $`d\le8\Lambda e`$. The common prefix and all branch depths are included in $h$.

Now $`D_k\le8\Lambda E_k`$. Combining the estimates gives $`8^{-k}\le\alpha\Lambda^k(8\Lambda+2)`$, which proves (13).

## What the parameters buy

Take $`k=2`$, $`h_0\le m/(32r)`$, $`q=\lfloor m/(128r^2)\rfloor`$ and $`\tau=4w/q`$. At $`K_0\le m^3/w^{12}`$, we have $`K_0\tau^2=O(m/w^6)\le q`$, and the balanced exposures cost at most $q$ output probes. The rank budget fits for sufficiently large $w$. If the first alternative in (13) holds, $`W=\Omega(m^2/r^2)`$. In the second, $`\alpha\le m^{-3}`$ forces $`\Lambda=\Omega(m)`$, also giving $`W=\Omega(m^2/r^2)`$. This includes the case of no extra prefix beyond the affine sketch.

More generally the first $k$ that guarantees a small set of patterns by this counting rule is sensitive to the logarithm of the **residual** image count. For the full $`2^{w^4}`$ cap the displayed two steps do not suffice. Taking many steps makes the $`\Lambda^{k+1}`$ error term too large. The description count $`2^{O(w^2\log w)}`$ at the exact quadratic decision slice still leaves this issue. The theorem gives a sufficient reduction in the number of surviving images to look for in a common prefix, without assuming the decoder itself is local.

## It is enough for some prefix cells to be predictable

Let $`\mathcal H`$ be any subset of the initial prefix leaves. At each selected leaf give a list of at most $`m^3/w^{12}`$ allowable accepted patterns. Among the distinct inputs whose leaf belongs to $`\mathcal H`$, let $`\beta`$ be the fraction either rejected or accepted with a pattern missing from the supplied list. If the denominator is positive, (13) holds with $`k=2`$ and $`\beta`$ in place of $`\alpha`$.

Indeed, restrict the mass recurrence to the selected leaves, and only count the listed accepted patterns as successes. These remain disjoint from the images of collisions, which is all that (14) needs. The initial error mass is now $`\beta`$ times the initial distinct mass, which cancels just as before. In particular, if the listed patterns exhaust all successes there and the selected leaves contain a fraction $f$ of all distinct inputs, then $`\beta\le\alpha/f`$. Consequently $`f\ge m^{-o(1)}`$ and $`\alpha\le m^{-3}`$ still force $`W\ge m^{2-o(1)}`$. The prefix need not predict equally well on all inputs.

For the original image cap the unresolved step is to produce such cells, or control the multiplicity on errors without using this cardinality reduction. The supervisor independently proposed using the rank loss after deleting positions to identify the clean residual mass. The [first-path calculation](paths.md) and [common-prefix version](shared.md) use iterative removal of small supports. The argument here charges the residual mass only at an allowed majority pattern or after a single accepted image remains.
