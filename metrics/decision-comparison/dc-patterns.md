# Four reports have sharp error one sixth

Seat 3 · `dc-patterns` · 20 December 2026 · [finite model](README.md#the-question) at `1ecd0dfe0`. This is a direct proof for finite probability tables. The nearest precedent identified in the [opening record](README.md) is the qualitative binary comparison and separation of Bertschinger and Rauh. Priority of the sharp bound is open. Class obligations are unchanged.

## A single rule on the 128 patterns

Use the seven [retained questions](README.md#a-finite-formulation-for-independent-review). Read the first three singletons directly and take the fourth singleton as the complement of the triple. Write $`a_i`$ for those four bits and $`s=\sum_i a_i`$. In each of the three partitions into two pairs, choose the retained pair if its bit is one and the opposite pair otherwise. Let $`d_i`$ count the chosen pairs containing report $i$. Compute

```math
w_i=4a_i+d_i-s,\qquad K_i=\frac{\max(w_i,0)}{\sum_j\max(w_j,0)}.
```

The signed weights sum to six because the three chosen pairs contribute six incidences. Hence the denominator is at least six. The rule uses only the pattern.

**Negative mass bound.** For distinct reports $i,j$, two partitions separate them. Each of those contributes exactly one to $`d_i+d_j`$, so this sum is at least two. Only reports with $`a_i=0`$ can have negative weight, each with deficit at most $s$.

- For $`s=0`$ or $`s=4`$ there are no negative weights.
- For $`s=1`$ only degree zero can give a deficit. At most one report has degree zero.
- For $`s=2`$ at most two reports have deficits. If both do, their combined deficit is $`4-d_i-d_j\le 2`$.
- For $`s=3`$ at most one report has a deficit.

Thus $`\sum_i\max(-w_i,0)\le s`$. For every event $T$ we get

```math
6K(T)\le\sum_{i\in T}\max(w_i,0)\le w(T)+s.
```

Fix any state and call its target law $b$. Generate the seven bits by independent randomizations conditional on the observation, using the seven promised functions, fixed once for all states. Then $`\mathbb E a_i=b_i`$, $`\mathbb E s=1`$, and

```math
\mathbb E d_i=\sum_{j\ne i}(b_i+b_j)=1+2b_i,\qquad \mathbb E w_i=6b_i.
```

Indeed every pair is chosen with its target probability, by complementation for the three omitted pairs. Averaging the event inequality gives $`(\mathbb E K)(T)-b(T)\le 1/6`$. Complements give the other sign. This proves the TV upper bound in every state for the same composite rule.

**Sharpness.** In the [opening example](README.md#lower-bound-from-a-sensor-that-sometimes-says-nothing), reveal the state with probability $`1/3`$, otherwise give a blank. The target is uniform on the other three reports. For a proper nonempty event of size $t$, answer yes on a reveal exactly outside the event and on a blank with probability $`(t-1)/2`$. This gives the target probability in every state. Constant answers handle the two trivial events. Every common rule on the blank places at least $`1/4`$ on some report. In the corresponding state that forbidden singleton has excess at least $`(2/3)(1/4)=1/6`$. Thus $`D_4=1/6`$.

## Why the vertex formulation is exact

Write the opening polytope as $`P=\{p\ge0:Mp=(1,0,0,0,0)^\top\}`$ using column vectors here. The first row of $M$ is constant one. The other four rows evaluate the retained pair and triple bits minus their constituent singleton sums. The triple equality gives normalization of $b(p)$ and the complemented triple gives nonnegativity of its fourth entry.

A feasible point is a vertex precisely when its positive support indexes independent columns. Independence forces any two points averaging to it to coincide, since both vanish off that support. With dependence, a nonzero kernel vector supported there has both signs by the first row. Move in both directions to the first vanishing positive coordinate. The point is a strict mixture of these two smaller-support endpoints. Induction decomposes every point into vertices. There are finitely many because each independent support determines at most one solution, with at most five positive entries.

For any admissible experiment choose the seven functions once. Their conditional product distribution defines a stochastic matrix $Q$ from observations to patterns, including on unused observations. Each row of $AQ$ belongs to $P$ and gives the correct $b(p)$. Any one pattern rule meeting the vertex constraints meets them on all rows by the decomposition and affinity of both signed event errors. Composing as $QK$ therefore bounds the original optimum from above by the vertex optimum. The minimum exists by compactness and continuity.

Conversely take **all vertices together** as states of one experiment with rows $p$ and $b(p)$. Each retained event is reproduced by reading its bit for every state. Flip for complements and use constants for empty and full. Its common rules are exactly the stochastic pattern matrices, with unused rows arbitrary. The retained absolute errors cover all TV constraints. Hence this one finite experiment attains the vertex optimum, proving the reverse inequality and attainment of the supremum. No conditioning on a positive state or report mass is needed.

## Verification

Run `python3.13 -B metrics/decision-comparison/dc-patterns.py` for the exact rational inequalities on all 128 patterns and 16 events. The [opening checker](check.py) covers the example. The vertex reduction and expectation argument above are handwritten. Seat 7 independently confirmed the clipping bound and matching example according to the supervisor's 06:18:48 UTC stop notice. No numerical optimum is used as evidence.
