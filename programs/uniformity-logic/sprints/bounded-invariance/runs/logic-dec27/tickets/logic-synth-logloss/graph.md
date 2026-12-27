# Spending the last two vertices

Use the sites and constants of [the local construction](local.md). Every site has $`C=2^c`$ vertices with just one exception. A site designated as the root of a computation has $`C-2`$. Whether or not it is such a root, its allowance of true starts is

```math
 C/2 - (C/R)\,[\text{terminal}] .
```

The bracket is one or zero according to the time field. Both allowances are positive integers. The size change can therefore take a correct structure just below a power of two without losing a true start.

## The computation field

Add an independent field for a blank nondeterministic machine with a fixed finite number of one-sided tapes, unit moves or stays, simultaneous instructions and a designated accepting halt with no continuation. Use the [receiver's child links and computation tests](https://github.com/amcnamara/research-complexity/blob/50ad449ea516c226369b328e282ff2c7c355513c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-probability/hierarchy.md) with width and height both doubling. Here are the details for this case.

* A site may be unused in this field. Otherwise it is a root or has one of four child slots $`(i,j)\in\{0,1\}^2`$. There are separate permutations for horizontal and time successors $H,V$ and the four child links $`D_{ij}`$. Require a root to have $`H(x)=V(x)=x`$ and marks for both the first column and the first row. Expansion or leaf status agrees across both successors. The two marks at a child are the parent's respective marks conjoined with $`i=0`$ and $`j=0`$.
* Require at each expanding parent $x$ the four indicated slots, including at failed children. The horizontal successor of $`D_{0j}(x)`$ is $`D_{1j}(x)`$ and that of $`D_{1j}(x)`$ is $`D_{0j}(H(x))`$. Vertically the successor of $`D_{i0}(x)`$ is $`D_{i1}(x)`$ and that of $`D_{i1}(x)`$ is $`D_{i0}(V(x))`$. A nonroot in a slot checks the inverse step to its expanding parent. Unused sites have no required links in this field.
* A leaf row has one tag, propagated by $H$. This is an inert tag, the accepting halt, or a transition index specifying old and new state and all reads, writes and moves. Start the first row in the initial state with blank tapes and one head on each tape exactly at the first column. No instruction may occur on the last row, recognized from the next first-row mark. At later rows after an inert row or a halt require inert. At a nonlast instruction row check reads at heads and forbid outward moves. Each next cell must have the resulting state, written symbol for each present head or old symbol otherwise, and precisely the arrivals from immediate neighbors or stays. Ignore wraparound arrivals beyond the column boundaries, and impose no vertical computation constraint across the last row to first row edge.

As in the binary forest, children of good parents have unique generating slots. Distinct good roots reach disjoint sites through their first failures. If a good root reaches no failures, all levels are disjoint, and the link equations force modular squares by induction. The four children replace each position by its two by two square. The marks occur exactly at the initial column and row, and the status is constant across each level. Finiteness forces a leaf square, where induction on rows gives a genuine accepting computation. In particular, **if no accepting computation exists, the number $y$ of checked computation roots is at most $2d$**. At most $d$ roots are themselves failed and each remaining root needs its own failed descendant.

Conversely a history of $v$ transitions fits the square of side $`2^j`$ where $j$ is least with $`2^j\ge v+1`$. Pad after the halt by inert rows. The computation including all earlier levels occupies

```math
 \sum_{i=0}^j 4^i \lt  6(v+1)^2
```

sites. Put it on that many of the $m$ sites when available, using just one root. All other computation fields are unused. No extra vertices or uncounted markers are needed.

## Graph implementation

This generalizes [the receiver's three permutations](https://github.com/amcnamara/research-complexity/blob/50ad449ea516c226369b328e282ff2c7c355513c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-probability/ports.md) to the required finite list. We detail the uniform dependence on $c$ because $c$ itself sets the site size.

Let $P$ be the number of permutation symbols, at least two. It is bounded by a fixed constant plus $c/R$ for a fixed machine. The letter count $q$ is bounded independently of $c$. In particular a type one filler uses a disjunction over incoming slots with no stored slot number. The much larger constants in the transition test and the type two slot number are fixed before $c$ is chosen.

Build a rooted full binary tree with $P$ leaves, replacing its $`2P-1`$ vertices by hubs. The root hub has a free tail and two internal incidence arms. A nonroot internal hub has its three internal arms. Each leaf hub has one inward and two external arms, the latter for the outgoing and incoming steps of its permutation. Use pairwise different codes for all $`6P-4`$ arm incidences. On one designated root arm use $q$ distinct reserved codes instead of one, one per site letter. All codes are in $`[2,k_0-2]`$ with $`k_0=6P+q+5`$.

An arm consists of $`k_0`$ path vertices from its hub and one side leaf at its coded position. Join the tips of the two arms for each tree edge. Join outgoing to incoming tips across sites according to the permutations. Even fixed points use distinct arms. This uses

```math
 g=2P-1+(6P-4)(k_0+1)
```

vertices off the tail. Take $c$ a sufficiently large multiple of $R$ so that $`C/2\ge g+k_0+4`$ as well as the earlier lower bound. The search terminates because $g$ is at most quadratic in $c$ for the fixed machine. Append an unbranched path of $`C-g`$ vertices at an ordinary root hub or $`C-2-g`$ at a computation root. In either case the first positions up to the allowance fit, and the tail length exceeds $`k_0`$. The resulting graph is simple and has maximum degree three.

**Reading one site.** Use ordinary two-variable first-order formulas with equality, adjacency and the actual singleton $F$ only. A unary formula can be checked for uniqueness and existence, and its neighborhood obtained by quantifying the other name. Boolean operations, equality and inclusion of these sets and fixed iterations are allowed. Each step therefore names a point by a singleton unary formula and can rebind variables internally.

From a tail start take distance layers from the singleton by repeated neighborhood and difference. For each depth mark points having no neighbor at the next depth. Work back by neighbors through successive layers to see which directions from the start lead to such terminals at that depth. Require a unique neighbor with two different terminal depths through $`C/2+k_0`$. In a correct site this is toward the root hub, since its two different side leaves are on shortest paths, and the free end supplies at most one depth the other way. Follow unique forward steps until the hub, trying each permitted distance and checking the start really is that numbered tail position.

From each named hub use the same test through depth $`k_0-1`$. Each arm neighbor has exactly the terminal depth one more than its code. The tail has none. Distances through the tips cannot interfere this early. Follow a connection by excluding the predecessor and leaf neighbors at each step. On a tail retain the final leaf. Require the exact table and uniqueness of the neighbor in each class. A weak site check recovers the whole internal tree, all vertices and the tail, verifies their distinctness and exact neighborhoods, allowing just one additional neighbor at each external tip. A checked site also crosses each external join, verifies the opposite weak site reached by the inward path from its leaf hub and checks the matching reverse tip and hub. Every site needed in a successful rule test, including at all walk prefixes, is required to be checked. Good means checked and satisfying the additional local tests, without any recursive test of goodness.

**Disjointness on arbitrary inputs.** A hub is externally recognizable for this argument as a degree-three vertex with no leaf neighbor. Inside a checked site these are exactly its hubs. The nearest such hub to any site vertex is unique and in that site. From arm position $i$ the two distances to endpoints along the forced chain are $i$ and $`2k_0+1-i`$, with $`i\le k_0`$. The opposite weak check forces the whole chain up to the far hub, with only the specified side leaves as exits. The argument applies also to a returning chain. A side leaf adds one step and a tail can exit only through the root. Sharing any vertex therefore implies sharing a hub. Its arm codes determine its role, inward path to the root, and from there the entire site. Checked sites are identical or disjoint, and the port maps between them are partial injections by the reciprocal joins. Every true start is in a good site's designated tail positions. On a correct realization every designated tail position votes, by the distance checks. This proof needs no global test from an unmarked position.

## Why the shortfall forces acceptance

Write $b$ for true starts and $`L=\lceil\log(n+1)\rceil=\lfloor\log n\rfloor+1`$. For a passing graph $`b\ge1`$, so $`m\ge1`$. We have $`n\ge (C-2)m`$, hence $`L\ge c-1`$ and $`L\ge\log m`$. With $a$ good terminals and $y$ computation roots as above,

```math
 n=Cm-2y+\xi,\qquad
 b\le C(m-d)/2-Ca/R,\qquad \xi\ge0 .
```

Here $`\xi`$ counts every other vertex. Suppose there is no accepting computation. Then $`y\le2d`$. The vote condition implies $`n/2-b\le n/L`$ even for odd $n$. Substitution and rearrangement give

```math
 Rm\ge La+RLd/2-R(L-2)y/C+R(L-2)\xi/(2C)
 \ge La+RLd/3 .
```

On the other hand $`Cm\le n+4d`$, $`n\ge Cm/2`$ and $`\log(1+x)\le 2x`$ for nonnegative $x$. Thus

```math
 c+\log m=\log(Cm)\le\log n+8d/n\lt L+16d/(Cm) .
```

From [the site bound](local.md#charging-fillers), $`a\le r\le a+d`$ and $`r\le m`$,

```math
 Rm\le r(c+\log m)+64ALd
 \le La+(64A+2)Ld .
```

For $`d\gt0`$ this contradicts $`R/3\gt64A+2`$. If $`d=0`$ and $`r\gt0`$, the last comparison is strict because $`L\gt\log n`$. If $`d=r=0`$, the site bound already rules out $`m\gt0`$. This excludes all spurious successes for a globally empty machine, on arbitrary disconnected graphs.

## Exact rounding on the intended sizes

In an intact realization with $`m=r2^t`$, $`r=k^h`$, $`h=2^t-(c+t)/R\ge1`$, use one computation root. Then $`Cm=2^{c+Rh+t}`$, and for $`n=Cm-2`$ the logarithmic denominator is

```math
 L=c+Rh+t=R2^t,\qquad
 \lfloor n/L\rfloor=Cr/R-1 .
```

The number of true starts is $`Cm/2-Cr/R=n/2-\lfloor n/L\rfloor`$, positive and at most half. This is exactly sufficient. With no computation root the same intact time and forest fields yield $`n=Cm`$. The denominator increases by one and the shortfall $`Cr/R`$ is then strictly too large.

[Ledger.lean](Ledger.lean) checks the site and vote inequalities from their numerical inputs, the contradiction from the logarithm comparison, and both integer rounding effects given the size identities. In the contradiction lemma the variable named $p$ represents $`c+\log m`$. The logarithm comparison there follows by multiplying the strict bound above by $r$, using $`r\le m`$ and $`C\ge16`$.
