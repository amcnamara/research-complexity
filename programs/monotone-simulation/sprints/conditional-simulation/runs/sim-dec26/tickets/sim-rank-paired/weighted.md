# Dense pairs of weighted stars

**Claim.** The [ordinary degree obstruction](degree.md) extends to all pairs, with arbitrarily many nonnegative weighted degrees of **bounded joint dimension per vertex**. The weights may be label-specific, real, asymmetric and different in every pair. The restriction is on their span. It is imposed across the pool at a given vertex. There is no common neighbor partition requirement.

Write $`V_i(x)=\sum_{j\ne i} w_{ij}x_{ij}`$ for the entire list of weighted degrees used at label $i$, so $`w_{ij}`$ is a vector of nonnegative entries. There is no relation required between $`w_{ij}`$ and $`w_{ji}`$. Assume

```math
\dim\mathop{\mathrm{span}}\nolimits_{\mathbb R}\{w_{ij}:j\ne i\}\le r
\quad\text{for every }i.
\qquad (8)
```

By equality of row and column ranks, this bounds the dimension spanned by the different weight profiles on the neighbors of $i$. For example, one arbitrary weighted degree at each vertex fits $r=1$, with different coefficients at all neighbors. Arbitrarily many pair-specific nonnegative mixtures of $r$ profiles also fit. Any number of ordinary degree cutoffs and direct uses of the central edge are allowed, with the ordinary all-ones profile counted if used.

Each test thresholds a sum

```math
H_D(x)=\sum_{i\lt j} f_{D,ij}\big(V_i(x),V_j(x),x_{ij}\big)
\qquad (9)
```

with arbitrary coordinatewise nondecreasing real maps. This includes differently weighted thresholds of the two rows, products of such indicators, and direct edge conditions, with nonnegative outer weights. The explicit shared bit is free of (8). A test may also use an increasing Boolean aggregation of this one sum and the full list of vertex vectors. Maps on a finite ordered domain only need an increasing extension to the arguments below. For a map increasing on the actually attained tuples under coordinatewise comparison, take the maximum over dominated attained tuples, using its minimum value if none.

For fixed $`r\ge1`$, polynomial pool and fixed $`b\ge1`$ simultaneous true tests, $`K=\Omega_{r,b}(n)`$ in the global [directional model](degree.md#which-implication-fails). Raw conjunctions use direct bits alone. The scheduled obstruction holds through arbitrary omissions with a starting weight independent of **all** weight profiles, even if chosen after the schedule. No ordinary-size assumption is needed.

## Separating the data and the helpers

Take $`h=\lceil v/2\rceil`$, $`u=v-h`$ and

```math
\lambda=\frac{2^{-30}}{(r+1)^2 3^r},\quad g=2^{30}b^2,\quad
t=\lfloor\lambda v/(4g)\rfloor,\quad d=gt,\quad H=4d.
```

At each label, remove $`p_0=\lfloor v/(2^{20}r)\rfloor`$ successive maximum determinant bases as in [the vector lemma](vectors.md#preparing-disjoint-sets-of-helpers). Call a pair exceptional if **either direction** is among its label's removed indices. There are at most $`v^2/2^{20}`$ such pairs. A label is light if it has at most $`v/4096`$ exceptional neighbors. At most $`v/128`$ labels are not light.

Choose $`u-H`$ helpers uniformly. At any label the expected number of removed bases wholly in the helpers is at least $`p_0 3^{-r}`$ for large $v$, by sampling at most $r$ indices without replacement. Empty bases count by index in the sequence. A label transposition affects at most two bases since successive bases have disjoint indices. By [the same exposure argument](degree.md#which-missing-edges-pay) with increment bound two, the probability of fewer than half the stated expectation is exponentially small in $v$ for fixed $r$. Fix helpers achieving at least that half at every label.

Choose a role set $U$ of $`2H`$ light nonhelpers. It can have fewer than $`H/64`$ exceptional neighbors within $U$ at every member. Indeed, among at least $`v/3`$ eligible labels sample uniformly. Conditional on including a specified vertex, the expected count is at most $`(2H-1)(v/4096)/(v/3-1)\lt H/256`$. The upper tail past $`H/64`$ is exponentially small by sampling without replacement. A union bound suffices. All remaining $`s=h-H`$ labels form a universal padding clique joined to everyone. This is a graph on the original $v$ labels.

## Targets before picking the core

Inside $U$ put in every exceptional pair. At each $`i\in U`$ the padding and the exceptional neighbors give a fixed vector offset. Every other pair in $U$ is a possible data edge, outside the removed indices at both ends. Prepare [the fixed targets (6)](vectors.md#one-initial-calibration-and-many-advances) with $`M=2H`$, $`J=d`$, using whole helper bases. The supply suffices, since eventually

```math
2M+d(2r+3)\le (r+5)H
\le p_0 3^{-r}/2 .
```

Write $`T_i(l)`$ for the target of label $i$ at level $l$. Each label uses only its own edges to helpers, distinct from those of every other role label. For the active labels the actual vector is at most the target before the next advance and at least that target after it, **even on temporary deletion of one present data edge**. A permanent insertion of a data edge may accompany the advance at both ends. The next target upper bounds the vector after the insertion and restoration. Which data edges are present at the start remains undecided when the targets are fixed.

For every test and $`0\le l\lt d`$ order the nonexceptional pairs in $U$ by decreasing

```math
\Delta_{ij}(l)
=f_{D,ij}(T_i(l),T_j(l),1)-f_{D,ij}(T_i(l),T_j(l),0).
\qquad (10)
```

Partition $U$ uniformly into a core $C$ of size $H$ with two designated disjoint sets $`A_0,A_1`$ of size $d$ each, and the four outside sets $`P_0,Q_0,P_1,Q_1`$ of size $d$ each. The first $`k=\lfloor d^2/(64b)\rfloor`$ positions in each order hit each $`P_j\times Q_j`$ in at least $`d^2/(8192b)`$ pairs for some common partition. Indeed the expected count is $`kd^2/\binom{2H}2\ge d^2/(4096b)`$. The bounded transposition estimate in [the ordinary case](degree.md#which-missing-edges-pay) on $`2H=8d`$ labels makes half-mean failure exponentially small in $d$ for fixed $b$. Take a union bound over polynomially many orders. In particular it was essential to sort before revealing these roles.

## No unintended clique

Make $C$ complete. Initially put in no further data edges. Later data insertions are only nonexceptional pairs across $`P_j\times Q_j`$. Realize the initial vector calibration only for the six designated sets, and subsequently advance only these sets. Vertices in the rest of $C$ have no edges to helpers. Allow arbitrary edges between the halves of a balanced bipartition of the helpers for filling.

Any clique in the graph with the padding removed contains at most two helpers. In the two $P$ sets together, any clique uses at most $`1+H/64`$ vertices since internal edges are exceptional. The same bound holds for the two $Q$ sets together. A helper sees at most $`2d=H/2`$ vertices in $C$, and a vertex of $P$ or $Q$ sees fewer than $`H/64`$ there. Thus a clique with an outsider has size at most $`H/2+4+2H/64\lt H`$ eventually. The only possible $h$-clique is $C$ with the padding. A single internal deletion suffices for a no at every step.

## Exact layers and the common deletion

Use $`K\le2td`$ original pairs with (2) and

```math
\begin{aligned}
C_r&=2r^2+4r,\qquad
W_0=\binom s2+s(v-s)+(10r+10)H^2,\\[0pt]
L&=3gC_r+b.
\end{aligned}
\qquad (11)
```

The nonpadding graph before filling starts with at most $`2H^2`$ edges inside $U$ and at most $`2H\cdot2Mr=8rH^2`$ helper insertions. Bring its weight up to $`(10r+10)H^2`$ by adding edges between helper halves. The total possible need for filling, including every later step, is at most

```math
(10r+10)H^2+2tdL
\le (10r+10+(3C_r+1)/8)H^2
\lt v^2/64 .
```

The last inequality follows from $`H\le\lambda v`$. There are more than $`v^2/64`$ helper pairs across the halves. Their use never changes a vector at a label in $U$.

Use [the ordinary alternating blocks](degree.md#advancing-two-alternating-groups). In a block, the active sets $`A_j,P_j,Q_j`$ start at common level $l$. Advance two unused core endpoints and $b$ disjoint unused pairs of outside endpoints per step. Insert the $b$ data edges of that matching. Finish the previous group by advancing $`3g-2-2b`$ vertices from it per step except in the first block, which needs no previous group. Everyone therefore advances at most once in a block and exactly once per completed appearance with its finishing block. At most $`3g`$ vertices are advanced per step. Equation (7) charges at most $`C_r`$ new helper edges per advance. Fill to exactly $L$ additions between the helper halves as needed.

At a retained equality, restrict the candidate deletion edges to nonexceptional edges on unused vertices in $`A_j`$. Of the more than $`d^2/4`$ available edges, at most $`dH/128=d^2/32`$ are exceptional. The first $k$ in each order for the chosen tests exclude at most $`d^2/64`$ more. Choose any remaining edge $e$. For each selected test take a fresh nonexceptional edge $z$ in its rectangle prefix. As in the ordinary construction, earlier insertions and unavailable endpoints cost at most $`3btd\lt d^2/(8192b)`$ positions in any prefix. Fill to $b$ by repeating the choice in any order. An empty pool can include a dummy constant test. At other steps use arbitrary unused core endpoints and this matching fill.

Let $x$ be the old graph, $`x'`$ the new one with all additions and $`y=x'\setminus\{e\}`$ at an exact hit. Every vertex vector in $y$ dominates its value in $x$. This follows at the endpoints of $e$ by (7), and at all other vertices by input monotonicity. At $e$ the old argument vectors are at most the two targets in (10) and the new ones at least the targets. Thus its decrease is at most $`\Delta_e(l)`$. At the selected $z$ both endpoint vectors cross their targets in the same direction, so its gain is at least $`\Delta_z(l)\ge\Delta_e(l)`$. Other summands only increase or tie. This uses the same pair of graphs for **all** comparisons and guards.

The no $y$ at weight $`c_i`$ therefore has strictly higher rank. Restoring $e$ yields the new yes. Apply the retained-pair induction from [the ordinary proof](degree.md) at every original step. This rules out the representation in the stated range. Since $`2td=\Theta_{r,b}(n)`$, the global conclusion follows.

**Boundary.** If each partner is allowed to insist on different individual neighbor bits as its weighted coordinates, the joint dimension can be linear in $v$. Nothing guarantees the required number of disjoint helper bases then. [The sparse pair proof](partners.md) handles arbitrary such functions with a linear pair count, using a different graph. The two conclusions do not imply their unrestricted combination.
