# Why nearly one comparison per table entry is insufficient

Let $X$ be the $N=2^{u^2}$ labelled binary relations on $u\ge2$ points, including loops. Relabelling acts simultaneously on rows and columns. Write $C$ for the number of orbits and $`c=C/N`$. Sorting the diagonal shows $`c\le(u+1)2^{-u}`$. For $`E:X\to\{0,1\}`$, let $m_O$ be the minority count in orbit $O$. The fraction of entries to change for invariance is $`\delta(E)=\sum_O m_O/N`$, since each orbit can independently be made constant.

Use a single path length $v$ at this size. The path program is zero off paths and outside the ordered prefix `1,2`. There are $M=(v-2)!$ suffixes and $p(E)$ is the probability of a change on swapping those first two labels, conditional on a uniform suffix. Equivalently it is the fraction accepting before the swap. Put $r=M/N$. Suppose for **every** table that

```math
a\delta(E)\le p(E)\le b\delta(E),\qquad 0\lt a\le b.
```

The size map and tests are independent of $E$ except for at most two nonadaptive bit queries at that size per suffix. Any assignment at one size extends by finite lookup to a clocked program, so the table quantifier is necessary. Even unlimited work between queries cannot avoid the bound

```math
a(1-c)\le bc+2\left(1-\frac{1-c}{r}\right). \qquad (1)
```

In particular **a fixed positive fraction of extra slots is necessary eventually**. For example, once $(1+a+b)c$ is sufficiently small compared with $a$, inequality (1) implies $r\ge1+a/4$. To see this directly, rearrange to $`1-c\le r(1-a/2+(a+b)c/2)`$. The coefficient of $r$ must be positive, and multiplying it by $1+a/4$ gives a limit strictly below one.

## Tests as oriented comparisons

A suffix cannot accept any invariant table. A test reading zero or one entry, the same entry twice, or entries in different orbits must therefore be identically zero. Every possible answer it sees occurs on an invariant table. The remaining tests use two distinct entries of one orbit and may accept `10`, `01` or both. Discard unused tests and put one undirected edge per remaining suffix in a multigraph on that orbit. Its weight is the number of accepted patterns, either one or two. Counting parallel edges separately is essential.

For any subset $S$ of at most half of one orbit, test both its indicator and the complement on **the whole table**. Both have distance $`|S|/N`$. Together their acceptances count the weighted boundary exactly once. Thus

```math
2ar|S|\le w(\partial S)\le 2br|S|. \qquad (2)
```

Every nonsingleton orbit graph is connected. In it, singleton tests bound every weighted degree between $2ar$ and $2br$. A highly unbalanced star cannot substitute for expansion with this upper bound. In fact, after symmetrizing by complements, the requirement is precisely two-sided control of cuts. In the constructions using XOR on every edge, the two directional contributions are already equal.

## Charging the branches of one tree

Fix an orbit of size $t$ with $e$ active edges. Choose a spanning tree, keeping the actual edge copies. There is a vertex $z$ whose removal leaves tree components of size at most $t/2$. For example minimize the sum of distances in the tree. Moving into a component of size $d$ would change that sum by $t-2d$.

Sum (2) over those components. The lower bound totals $2ar(t-1)$. Tree edges crossing a component boundary are incident with $z$, charged once, and cost in total at most $2br$. Each of the $e-t+1$ remaining edges crosses at most two component boundaries and contributes at most four. Consequently

```math
2ar(t-1)\le 2br+4(e-t+1).
```

This still holds for a singleton orbit, with no edges. Summing and using at most $M$ active edges yields $`2ar(N-C)\le2brC+4(M-N+C)`$, which gives (1).

## Consequence for the path length

Let $`k=\min\{j\ge0:j!\ge N\}`$. The [factorial threshold lemma](../logic-path/rounding.md#lemma-on-factorial-thresholds) in `logic-dec27/logic-path` at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1` gives, for every fixed $\lambda\gt1$, unbounded $u$ and integers $l$ with $l!/N\to\lambda$. Necessarily $l=k$ eventually since $(l-1)!/N\to0$. This is a prior hand deduction. It uses a local quadratic approximation to the inverse log factorial and a shrinking interval, stronger than fixed-interval equidistribution. Taking $1\lt\lambda\lt1+a/4$ rules out **any** eventual bound $v\le k+2$. It does not rule out $k+2$ on subsequences with sufficient slack. The same lower argument would survive pooling equally weighted suffixes over smaller sizes for this table since $`\sum_{j=0}^k j!\sim k!`$.

## Adverse cases and verification

* In the [previous anchored fixed-query construction](../logic-path/groups.md) at the same revision, take only diagonal matrices with $`\lfloor u/2\rfloor`$ loops. They form an orbit of size $`t=\binom{u}{\lfloor u/2\rfloor}`$. With two fixed queries the local tests compare each other point to the unique sorted root. The root stabilizer adds only self-comparisons. A flip of the root triggers $t-1$ tests, a flip of a leaf just one, with identical distance $1/N$. No common normalization can give fixed two-sided constants for this family. A chain on the same orbit has small degree but the first half has boundary one.
* Run `python3 -B obstruction.py`. [The control](obstruction.py) recovers the actual root and leaf counts through size four, checks 1,728 oriented four-point plans, and finds a single crossing for 462 points of a 924-point chain. Integer comparisons at $u=66,401,625$ give $k=565,13138,29173$. The last two already exclude $a=1/20$ and $b\le4$ for $v=k+2$ by (1).
* In `lean/` run `lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-density/Cuts.lean` with pinned Lean 4.19.0. [Cuts.lean](Cuts.lean) proves the complementary identities and `PathDensity.centroid_budget` for disjoint branch indicators with the stated tree incidence property. `PathDensity.excess` sums the lower bounds with a common integer denominator. Rational bounds suffice by slightly weakening real constants. The four `#print axioms` reports use only `propext` and, except for `complementary`, `Quot.sound`. The graph reduction, choice of centroid and limiting argument are hand proofs.
