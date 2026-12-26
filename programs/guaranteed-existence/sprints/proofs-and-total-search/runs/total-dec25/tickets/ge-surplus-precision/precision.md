# Uniform precision forces large support

[Surplus register](../../../../../../OBLIGATIONS.md) · [Finite checks](marginal.py) · [Two cancellations](Marginal.lean)

**Lower bound.** Use exactly the deletion-minimal triple formulas of [the construction](../ge-surplus-minimal/minimal.md) at `1c113219817c66f7baf3adf3ed6cd6c258c2352d`, with $`N=12795n`$ actual inputs and $`4N/3`$ clauses. A mask is a conjunction fixing a clause false and testing any additional input literals. Use either sign, no extensions, and one list for the entire cube. Merge identical masks and charge the remaining nonzero coefficients by their count $J$. If

```math
\left|1-\sum_{i=1}^J c_i W_i(x)\right|\le\varepsilon
\quad\text{at every input }x,\qquad 0\le\varepsilon\le1/3 ,
\qquad (1)
```

then for an absolute $`c\gt0`$ and sufficiently large $n$,

```math
\log J\ge c\left(\log N+\min\{N,\log(1/\varepsilon)\}\right).
\qquad (2)
```

Interpret the minimum as $N$ at zero error. There is no degree, absolute mass, precision or symmetry hypothesis. Logs are natural. The argument constructs signed matching weights for this list. The signed weights need no a priori bound on the $`c_i`$.

## First restriction and the failure of exact formalization

Every clause has an input where only that clause fails. By (1) at least one mask is needed per such input, and no mask serves two. Thus $`J\ge4N/3`$. The same argument gives mass at least $`(1-\varepsilon)4N/3`$.

For the precision term, apply the earlier simultaneous filling by constants and signed copies, through the switches, split words, directed chains, enforcers and occurrence padding. This sends every mask to zero or a single permitted mask on the starting sparse functional board $G$, regardless of joint helper tests. The error bound holds everywhere on the smaller cube and support does not grow. We recall the exact graph premise from [the three-neighbor construction](../ge-surplus-short/projection.md) at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5`. There are $`2n`$ rows of degree three and $n$ holes of degree six. For $`s=\lfloor 2^{-48}n\rfloor`$, each $k$ rows with $`1\le k\le s`$ touch more than $`7k/4`$ holes. By counting multiplicities, more than $`k/2`$ holes are unique to one of these rows. The inputs are mark bits on edges. The violations are an empty row or any two marks at the same row or hole.

The [old formal comparison](../ge-surplus-unrestricted/direct.md) uses [Braulov, Filmus and Smal, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10). Its polynomial must vanish at every assignment of complementary Boolean twins. A small nonzero residual cannot be a sum of multiples of the twin axioms, since those multiples vanish there. Scaling a proof of one by $`1-\varepsilon`$ already exhibits this failure. Instead, we will test the residual itself.

## A restriction with two guarantees

Join two holes when a row touches both. This graph has degree at most twelve. Write $`B_j=\sum_{i=0}^j 12^i`$, an upper bound on the number of holes within distance $j$. Assign independent continuous uniform priorities to the holes, and independently choose one of the six incident rows uniformly at each hole. Keep a hole if its priority is least within distance fifteen. Ties have probability zero. At every kept hole mark its chosen edge, clearing all other incident edges of that hole and of the chosen row. Kept holes are at distance at least sixteen, so the marks are disjoint. Leave every other bit free. No old source becomes a constant violation. Surviving sources are violations on the residual graph obtained by dropping those rows and holes.

**Wide masks.** At any specified edge, either prescribed bit is contradicted with probability at least $`1/(6B_{15})`$ by the experiment at its own hole alone. In a mask fixing $k$ edges choose one test per hole and greedily keep holes at mutual distance greater than thirty. At least $`k/(6B_{30})`$ remain. Their local killing events are independent because the priority neighborhoods and the choices are disjoint. Thus a mask survives with probability at most $`\exp(-\lambda k)`$ where

```math
\lambda=\frac1{36B_{15}B_{30}},\qquad
w=\left\lceil\lambda^{-1}\log(2J)\right\rceil . \qquad (3)
```

By a union bound some restriction kills every mask of width greater than $w$ in the projected list. This chooses the restriction after seeing the masks, with no reference to the coefficients.

**Residual expansion.** Every such restriction leaves at least $`k/4`$ unique neighbors of any $`k\le s`$ surviving rows. Decompose those rows into components using shared holes **before** deletion. Their original neighborhoods are disjoint. In a component of $t$ rows the union of their triangles on holes has a spanning tree of at most $`2t`$ edges, since one can first connect each triple with two edges. Doubling its edges gives a closed walk of length at most $`4t`$. If $`h\ge2`$ kept holes occur there, successive first visits in cyclic order are separated by at least sixteen steps, including the return to the first. Hence $`16h\le4t`$. This deletes at most $`t/4`$ of the more than $`t/2`$ unique holes. If $`h\le1`$, the same conclusion about the remaining count holds for $`t\ge4`$. For $`t=1,2,3`$ the original counts are at least $`3,2,2`$ respectively. Summing proves the claim. The residual degrees are bounded by three and six.

## Signed matchings on small sets of rows

Use the residual graph from now on. For a set $T$ of at most $s$ rows call a row private if it has some neighbor used by no other row of $T$. Write $`P(T)`$ for these rows. For each such row choose its first private hole in a fixed order. At least $`|T|/12`$ rows are private because each can account for at most three unique neighbors.

Define an integer signed measure $`\mu_T`$ on injective choices of one incident hole for each row of $T$. Start with weight one on the empty matching. For nonempty $T$ use

```math
\mu_T=\sum_{\varnothing\ne A\subseteq P(T)}
 (-1)^{|A|+1} L_{T,A}\mu_{T\setminus A}. \qquad (4)
```

Here $`L_{T,A}`$ appends all the prescribed private edges for $A$ **as chosen in $T$**. None can collide with a remaining edge or another appended edge.

**Deleting a private row gives exactly the smaller measure.** Induct on $`|T|`$ and take $`i\in P(T)`$. In the marginal dropping $i$, the singleton summand $`A=\{i\}`$ gives $`\mu_{T\setminus\{i\}}`$. Every nonempty $A$ missing $i$ pairs with $`A\cup\{i\}`$. In the former term $i$ remains private in $`T\setminus A`$, so by induction its deletion gives exactly the same measure on the other unfilled rows as in the latter term. The appended edges for $A$ agree, and the signs are opposite. This proves consistency for such deletions and total mass one. The [powerset cancellation](Marginal.lean) checks the arithmetic coefficientwise.

### Bounding the absolute sum without a factorial

Expand (4) down to the empty set. A history is an ordered partition of $T$ into $b$ nonempty blocks of rows taken while private. It has sign $`(-1)^{|T|+b}`$ and specifies one matching. Counting histories without their signs would already count all singleton orders for disjoint rows.

The graph joining rows that share a hole has maximum degree fifteen. Record on each edge whether the first endpoint leaves earlier, simultaneously or later. For each realizable record the following hold.

1. Every ordered partition with these comparisons is legal and produces the same matching. A hole is private at the removal of its row exactly when every other user in $T$ left strictly earlier. This is decided on the recorded edges alone. In particular the least eligible hole is fixed.
2. Contract the components of equality edges and orient the remaining comparisons. They give an acyclic order on $p$ classes. Each ordered partition of these classes strictly respecting all arrows realizes that record, including ties between incomparable classes. Conversely every realizing partition arises this way.
3. The sum of $`(-1)^b`$ over these ordered partitions is $`(-1)^p`$. Indeed the empty order contributes one. Otherwise the first block can be any nonempty subset $A$ of the set $D$ of minimal classes. By induction the sum is $`-\sum_{\varnothing\ne A\subseteq D}(-1)^{p-|A|}=(-1)^p`$. This is the strict order-polynomial reciprocity calculation at minus one, proved directly here.

Each record therefore costs just one unit before merging records with the same matching. There are at most three choices per edge. In particular

```math
\sum_M|\mu_T(M)|\le3^{15|T|/2}. \qquad (5)
```

### Closing the queried rows

If $`24w\gt s`$, (3) already gives $`\log J=\Omega(n)`$ for all sufficiently large $n$. Suppose $`24w\le s`$. For $`|X|\le w`$ let $`C(X)`$ be the union of the sets $T$ satisfying

```math
X\subseteq T,\qquad |T|\le s,\qquad P(T)\subseteq X . \qquad (6)
```

Each has at most $`12|X|`$ rows. The union of two has at most $`24w`$ rows and still satisfies (6), since a row private in the union is private in every constituent containing it. Iterating gives $`|C(X)|\le12|X|`$. In particular $`C(\varnothing)=\varnothing`$. For $`X\subseteq Y`$ the union $`C(X)\cup C(Y)`$ likewise qualifies for $Y$, so the closures are nested.

For $`C(X)\subsetneq T\subseteq C(Y)`$ there is a private row outside $`C(X)`$. Otherwise every private row of $T$ would belong to $`P(C(X))\subseteq X`$, contradicting maximality in (6). Thus we can reduce $`C(Y)`$ to $`C(X)`$ by deleting private rows. By (4), the marginals $`\nu_X`$ of $`\mu_{C(X)}`$ on $X$ are mutually consistent for all these small sets. Their absolute sums are at most $`3^{90|X|}`$ by (5).

It would be wrong to delete arbitrary rows in (4). For example take the two neighborhoods $`\{0,1\}`$ and $`\{0\}`$, ordering hole zero first. On the two rows the first row uses one, whereas on its own it uses zero. Closing the first row adds the second one.

## A quantitative obstruction to the residual

Work in the unique multilinear representation on the residual cube. On each positive monomial of degree at most $w$, evaluate its indicator on the matching of its touched rows $X$ and sum against $`\nu_X`$. Extend linearly to a functional $`\Phi`$. The constant has value one. Every width-at-most-$w$ mask can be evaluated on the common set of all its touched rows by consistency, including negative literals after expansion. Consequently **every surviving mask has value zero**. Matchings select exactly one mark per touched row and have no shared holes.

Let $`R=1-\sum_i c_i W_i`$ after the restrictions. Its multilinear expansion has degree at most $w$ and at most $`1+J2^w`$ monomials. The coefficient of a monomial on a set $F$ is $`\sum_{E\subseteq F}(-1)^{|F|-|E|}R(\mathbf1_E)`$, where all outside bits are zero. Thus every coefficient has magnitude at most $`2^w\varepsilon`$, even when the original coefficients were arbitrarily large. Equivalently, applying the functional uses only a signed combination of point evaluations of the residual on the **candidate monomial support**. Its absolute cost is bounded by the product below.

```math
1=|\Phi(R)|\le(1+J2^w)\,2^w\,3^{90w}\,\varepsilon . \qquad (7)
```

For positive error this gives $`\log(1/\varepsilon)=O(\log(2J))`$. At zero error the small-width case is impossible. Combining both regimes with the private-witness bound proves (2). The estimate uses uniform error only after applying the same filling and the same restriction to the full list.
