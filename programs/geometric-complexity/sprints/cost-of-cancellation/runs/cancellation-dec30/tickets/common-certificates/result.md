# Common certificates can require high joint information at counting width

SLACK · [Proof register](../../../../../../OBLIGATIONS.md) · Candidate with author checks

**Decision.** Small physical width alone cannot guarantee a grouping that hides most weight information and also has little selector information per row. This obstruction survives minimization, including deletion, redesign and free reselection of optimal multipliers. A single continuous subfamily has minimum physical width $\Theta(D\log D)$ and violates the proposed simultaneous economy. The full assignment box still has an open width gap.

## What is charged

Start with [the fractional comparison test (26)–(31)](../continuous-walls/patches.md) at `d12d8fa890cf6158ce1ed3726554104d74a76432`. Use one split with $n$ labels in total and $D=n(n+1)/2$. The prices reveal the independent positive weights and the totals of fractional bipartite assignments. At each price use one vector of optimal nonnegative multipliers across **all** comparisons. Fix one column per visible sum of a word and a point of an arbitrary added polytope, across every price and including losing translations. The physical width $r$ counts inequalities once, allowing free equations, unbounded fibers, all ties and exact real values. No randomization or approximation is used in the representation. The distribution below measures variation of a deterministic certificate.

Use a finite label $\Gamma$ for a common nonnegative dictionary on each group. On the [guarded experiment (8)](entropy.md), $A$ is the tuple of independent selector choices and $X$ the independent ordinary weights. Use $s$ tested selectors and $s$ ordinary labels on each side. For row $\ell$, $B_\ell$ records which entries are positive after taking the maximum over omitted right labels, for every selector and left subset. Define in nats
```math
        H=\mathcal H(\Gamma\mid A),\qquad\space
        I=\sum_{\ell=1}^r\mathcal I(A;B_\ell\mid X).
```
Use the same choice throughout each optimization. Weak orders of these maxima with ties can replace the bits.

## Sharp test at low width

Take fixed contrast, $\omega=\log_2 7$, $`s=\lfloor n^{2/\omega}\rfloor`$, $\kappa=(3-\omega)/2$ and $L=\lceil s^\kappa\rceil$ equally spaced levels. On the **one** price family $W^+$ of [the minimum theorem (25)–(26)](minimum.md), allow any physical width up to $C D\ln n$ for a sufficiently large constant $C$. Every eligible design satisfies
```math
              (r+I)e^{2H/s^2}\ \ge\ c\,s^3/\ln^3 s .
```
The right side grows as $`n^{6/\omega}/\ln^3 n`$ up to constants, faster than counting. In particular, $H=O(s^2)$ forces $`I/r=\Omega(s^{3-\omega}/\ln^4 s)`$. The two infima on the grid are
```math
 \begin{aligned}
 \inf(H+I)&=(\kappa+o(1))s^2\ln s,\\[0pt]
 \inf\left(H/s^2+\tfrac12\ln(1+I/r)\right)&=(\kappa+o(1))\ln s .
 \end{aligned}
```
The raw sum is smaller than physical width. The obstruction to the proposed transfer is the joint tradeoff. Each separate minimum can be zero on the same enlarged representation for arbitrary comparison dictionaries. Requiring an actual winning translation per label and its fixed columns preserves both displayed joint infima to leading order.

* [Continuous control (14)–(15)](control.md) includes all assignments at uniform weights, a full-dimensional central region with probability at least $1-\exp(-\Omega(n))$ under independent uniform fractions for every weight matrix, and a growing guarded block with $`2^{s^2}`$ incompatible nonstar tuples at one matrix. The information bound applies even on the continuous block. The cheap subdivisions of [the parent](../continuous-walls/refinement.md) can be added or removed at counting cost.
* [Projection control (23)–(24)](marginals.md) gives the full projection onto the weights and any $\lceil\log_2 n\rceil$ selectors on the same table. [Grid columns (16)–(18)](fixed.md) add the separated layer used for the sharp infima. A single maximizing point per matrix works there for all tuples. All other columns are paid. Both the table and the added lift cost $O(D\log D)$.
* [The adaptive estimate (19)–(22)](weak.md) also tests actual losing columns after admissible common offsets. For translations and offsets fixed per pair across all tuples and weights, the mean residual must be $`\Omega(s^{3-\omega}/\log^7 s)`$ at counting width. Allowing the label to depend on the weights can reduce this to zero on the separated grid. The price of that choice is visible in $H$.

## Why the transfer fails and where to test next

[Reduction (4)](features.md) compares restricted physical width with the number of arbitrary nonnegative features for the same information constraints. Five genuine pyramid facets per bounded feature suffice on top of any physical representation. Every old fixed-column identity survives. [Tree dictionaries (6)–(7)](trees.md) use only $O(D)$ features throughout the full box, with a leading-order label count lower bound at small feature budgets. [Opposite choices (13)](extremes.md) show why separate minima miss the obstruction. [The joint estimate (9)–(12)](entropy.md) charges squared norm on disjoint column positions to control all the conditional weight scales at once.

On the **full** balanced box the joint estimate with $s=\Theta(n)$ forces $`r\ge n^{3-o(1)}`$ if one can achieve $H=o(n^2\ln n)$ and $`I/r=n^{o(1)}`$ together at fixed contrast. No such universal extraction is proved. The adverse family permits every small projection but omits many simultaneously unrestricted selectors at one nonuniform matrix. The next distinct test is to require overlapping large blocks of unrestricted selectors at that same matrix, with actual columns shared across blocks. A useful first target is a bound on the residual in (19) at low conditional label cost using those overlaps. The grid construction uses strict linear separation and supplies no such bound. A lower bound on physical width above counting remains open for the full box and the global cancellation problem.

[Evidence and replay](evidence.md) separate prior work, publication versions, graph coverage, finite checks and the eight formal lemmas. The global claims await independent review. Literature priority remains open.
