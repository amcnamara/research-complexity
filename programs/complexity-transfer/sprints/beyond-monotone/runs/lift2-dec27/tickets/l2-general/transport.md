# A ceiling for unrestricted separate maps, including shared blocks

**Candidate for the gadget obligation.** There are fixed positive-expansion cubic and four-regular host families of logarithmic girth for which even **arbitrary nonlinear** two-address tables cannot import a linear exponent by the large-alphabet comparison below. On the same families the sum of the source orders is sublinear even for a simultaneous projection of an OR or an AND. Host vertices, edges and table computations may be shared. The only restriction on dependence in the one-source case is separation of the two players and the specified decoder guarantee.

## Quantifiers and conclusion

Let the simple host $H$ have order $v$, maximum degree at most $`\Delta`$, girth at least $`g\ge3`$ and any odd-total charge. Each edge has one address bit and two table bits. There are $`r\ge1`$ independent source instances, each on a connected simple graph of order $`n_i`$ and maximum degree three, with odd-total charge and at least $`\rho n_i`$ crossing edges on every cut with both shores of size at least $`n_i/3`$. Take $`0\lt\rho\le1`$. Fixed positive edge expansion $`\beta`$ suffices with $`\rho=\min(1,\beta/3)`$. Write $`n=\sum_i n_i`$. Each source edge has an address among $M$ letters and an arbitrary $M$-bit table. All private inputs are unrestricted and every pair must work. The output sought is a vertex at which the addressed values have incorrect incident parity.

Each host vertex $w$ has a fixed list $`J_w`$ of at most $`\lambda`$ source names $(i,z)$, with block number $i$ and vertex $z$. The maps are deterministic and free, with no communication or error. Allow either of two hypotheses.

* **OR.** For each $i$, Alice maps the row of block $i$ alone to a host row of selectors $`s_i`$. Bob maps the whole tuple of table inputs to **one** host table assignment. For each $i$ and every pair, each defect $w$ on that host comparison must have some $`(i,z)\in J_w`$ with $z$ a genuine defect in that block.
* **AND.** Alice maps the whole tuple of rows to **one** host row. For each $i$, Bob maps the table input of block $i$ alone to a host table assignment. Each host defect for this choice of $i$ must again list a genuine defect in that block.

In particular for $r=1$ the two hypotheses agree. The decoder may be a single fixed name. Neither a sparsity bound, a common advice bound nor affinity of any selector or table bit is assumed.

Put $`c=1+\Delta+\lceil\log_2(\Delta+1)\rceil`$. Fix positive integers $u,d$ with $`d\ge4c(u+2)`$, and take $`M\ge q=2^{8d+1}`$. For the [hosts constructed here](hosts.md#one-family-with-three-simultaneous-properties), if all $`n_i\ge\log_2 v`$, then

```math
n=O_{\rho,\Delta,\lambda,u,d}\left(
  \frac{v}{(\log_2 v)^{u/(2u+2)}}\right).
\qquad (4)
```

For $`\Delta=3,4`$ take $u=126,d=4096$ and the external $`M=2^{32784}`$, giving exponent $63/127$ on the logarithmic divisor. The bound holds simultaneously over the number, graphs and charges of the sources, the maps and the choice of host charge. At larger fixed alphabets the power can approach $1/2$ from below. The ceiling concerns this import of hardness. It gives no upper bound on an unrestricted host circuit or rectangle DAG.

## Why projections have this form

On the [closed port promise](../../../../CONTROL.md#the-promise-matters), a positive input contains the port word of a raw row. A negative input is contained in the port word of a raw column. A directed disagreement at the row tuple of a vertex is exactly a parity defect on those two witnesses.

For the [OR projection](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md) use a raw source row in position $i$ and zeros in all other positions. Select any witnessing host row in its image. For each tuple of raw source columns choose one host column dominating its whole image. For the [AND version](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) use all raw rows and put a raw column in position $i$ with ones elsewhere. Here use a common host row for all tests. All choices are private and can be fixed by an arbitrary public ordering.

Suppose each output port of this promise map is any monotone function of at most $l$ source ports. For each host vertex list the block and vertex names of all source ports used at its at most $`2^\Delta`$ ports. Then $`\lambda=2^\Delta l`$ suffices. Indeed at a host defect the host row port is enabled in the positive image and disabled in the negative image. Some used source port has the same directed disagreement by monotonicity. It must be in block $i$ by construction. This includes ordinary projections with $l=1$ and constants. The assertion is a necessary condition on these maps. Merely representing a function whose separators happen to have a certain size does not supply the required promise map.

## A finite estimate

Use $B(H)$ from [the conserved product test](hosts.md). Write

```math
a=\max(1,v/n),\qquad
\Gamma=4096(\Delta+1)\lambda/\rho,\qquad
L=\max(2^{128\lambda},\lceil(\Gamma a)^{1/u}\rceil),\qquad
K=\Gamma a L .
```

Assume $`\lambda\ge1`$ and $`\min_i n_i\ge K`$. We will show

```math
\frac{\rho n}{24L}\ \le\ (\Delta K+2)\left(2B(H)+\frac{|E(H)|}{g}\right).
\qquad (5)
```

All row restrictions and all auxiliary spaces below are in the proof only. Restrict the source alphabet to the first $q$ letters, extending table inputs by fixed unused bits wherever needed. Let a full Alice input be a tuple $x$ of all the rows, with uniform independent letters initially.

## Many path tests

In each source, run depth-first search until exactly $`\lceil n_i/3\rceil`$ vertices have finished. The only edges from finished vertices to the complement go to the current stack, which is a simple path. The middle-cut condition and degree bound show that this stack contains at least $`\rho n_i/3`$ vertices. Partition it into disjoint consecutive paths on $L+1$ vertices, dropping a remainder. There are at least $`\rho n_i/(12L)`$ paths since $`n_i\ge K`$. For each such path let its terminals be all host vertices listing at least one of its source vertices. A listed name is used on at most one path. Summed over paths the terminal counts are at most $`\lambda v`$. Retain only paths with at most $K$ terminals. There remain $`m\ge\rho n/(24L)`$ paths.

Write $X$ for the current nonempty subset of Alice tuples, with deficiency $`\delta`$ the negative binary log of its density. While $`\delta\lt 2m`$ some retained path has projection density at least $1/4$ on its edge addresses. Otherwise the full-product measure of the intersection of the $m$ projection events is less than $`2^{-2m}`$ by disjointness.

For such a path in block $i$, choose a fixed edge word with sole defect at its **last** vertex by solving on a spanning tree from the leaves. Use that word as constant tables off the path. On the path add its fixed bits to the [opposite-pair tables](path.md) with Bob's bits arbitrary. Thus exactly the transitions of the path problem are defects, using virtual zero and one. Exterior row choices have no effect. Every host defect must be at one of the at most $K$ terminals. This works even with chords of the path.

## One changing row across all blocks

In the AND case let $s(x)$ be the common host row. In the OR case write $`s_i(x)`$ for the host row of block $i$, ignoring the other inputs, and put $`s(x)=\sum_i s_i(x)`$ over the binary field. This auxiliary row need not witness anything.

For OR choose in each block $j$ a name $`z_j`$ listed as seldom as possible. Let $`F_j`$ be the host vertices listing it. For the path test in block $i$ set the Bob input in every other block $j$ to fixed flat tables with sole defect $`z_j`$. **Before the first round** fix the bits of $`s_j`$ at all edges incident to $`F_j`$, for every $j$ simultaneously, to one most frequent joint pattern. Its deficiency cost is at most

```math
\Delta\sum_j |F_j|
\le\frac{\Delta\lambda v}{\min_j n_j}
\le\frac{\rho n}{4096 L}\le m .
```

For every path table choice, all defect bits on the idle comparisons are now constant as functions of $x$ in the surviving set. At $`F_j`$ this follows by the fixing. At all other vertices they are zero by the decoder. Their values may depend on the active block and its Bob input. This is the only initial fixing. For AND start with the full set.

Let $`D_h(y)`$ be the difference of the two host entries on edge $h$ for a particular path test with Bob input $y$. Denote the actual defect at $w$ on the active comparison by $`f_w(x,y)`$. For all $`x,z\in X`$,

```math
f_w(x,y)+f_w(z,y)=
\sum_{h\ni w}(s_h(x)+s_h(z))D_h(y).
\qquad (6)
```

In AND the offsets and charge cancel directly. In OR add the zero changes of all idle comparisons. Each uses the **same** difference vector. In either case $f$ refers to the original comparison. Equation (6) persists under arbitrary correlated restrictions of $X$. Its proof needs no relation between the tables for different $y$.

## Conserved directions and their cost

We recall the [marked projection argument](https://github.com/amcnamara/research-complexity/blob/09807067f1e1b13162a8e6cf6a4b4dafbe930600/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/proof.md#a-space-of-coefficient-changes) with the modifications needed for changing path tests. Let $A$ be the host edges whose $`s_h`$ is nonconstant on $X$. Set $`p_h=[s_h]`$ as functions on $X$ modulo constants. Maintain a linear space $V$ on coordinates $A$, initially zero, such that

```math
\sum_{h\in A:\ h\ni w} p_h u_h=0
\qquad (w\in V(H),\ u\in V).
\qquad (7)
```

Here $V(H)$ denotes the host vertices. On shrinking $X$, project $V$ to the remaining nonconstant coordinates. This preserves (7). Write $`q_h`$ for the readout of coordinate $h$ on $V$. The assignment $`p_h\otimes q_h`$ satisfies (2) by (7). Say the space is marked if $`\dim V`$ edges are separately independent in both lists. Begin each round marked.

**Repairs.** If unmarked, [matroid intersection, Theorem 6.1](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=4) on the two lists gives $`S\subseteq A`$ with

```math
j=\dim\langle p_h:h\in S\rangle
\lt \dim V-\dim\langle q_h:h\in A\setminus S\rangle
=\dim V[S],
```

where $V[S]$ consists of vectors supported in $S$. In particular $`j\ge1`$. Fix the $`s_h`$ on $S$ to one most frequent joint pattern, costing at most $j$ deficiency bits because a basis determines the other functions up to constants. Project as above. We lose at least $j+1$ dimensions. Repeat until marked.

**Old dimensions.** Within one whole round let $U$ be the set of edges leaving $A$, and $l$ the dimension of the old space at the start. Its dimension loss is $`b=\dim V[U]`$. On that subspace the old marked readouts still span the dual, and those outside $U$ vanish. Select $b$ independent ones in $U$ and use their **old** first factors. This gives a conserved assignment on $U$ alone with $b$ marks, using (7) for vectors supported there. The $U$ from different rounds are disjoint. Use direct sums in both factor spaces for the assignments from all rounds and the final marked space, extending by zero. Even at a shared vertex each summand conserves. Hence

```math
\sum_{\mathrm{rounds}} b+\dim V_{\mathrm{final}}\le B(H).
\qquad (8)
```

The [earlier Lean restriction](https://github.com/amcnamara/research-complexity/blob/09807067f1e1b13162a8e6cf6a4b4dafbe930600/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/Loss.lean) verifies the independence transfer to the lost subspace. The direct sums do not require the old subcubic assumption.

## A round

Choose a path as above while $`\delta\lt 2m`$. Denote the current row set, active coordinates and marked space by $X,A,V$, keeping this notation for their **pre-round** values throughout the argument. Fix the auxiliary bits $`s_h`$ on all edges incident to the path terminals to a most frequent joint pattern. This costs at most $`\Delta K`$ deficiency bits. Call the surviving active coordinates $A'$ and put $`U_0=A\setminus A'`$.

For **every** path input $y$, $`D(y)|_{A'}`$ now satisfies (7) on the smaller row set. At terminals all incident auxiliary selectors are fixed. Elsewhere the left side of (6) vanishes identically. There are two possibilities.

1. Some $`D(y)|_{A'}`$ lies outside the projection of $V$. Adjoin **one** such vector to that projection. Restore a marking by the repairs above.
2. For each $y$ there exists $`u(y)\in V`$ agreeing with $D(y)$ on $A'$. Restore the marking without adding anything. In this case $`|U_0|\ge g`$, as proved below.

No single choice of a large vector before the pins is required. A path may have an enormous number of table inputs. In the second case the set $`U_0`$ is the same for all of them.

### The small forest contradiction

For case 2 suppose $`|U_0|\lt g`$. Apply (7) on the **old** set $X$ and choose any fixed $`z\in X`$. For every $y$ choose a correction as above. Then on all of $X$,

```math
f_w(x,y)= f_w(z,y)+
 \sum_{h\in U_0:\ h\ni w}
 (s_h(x)+s_h(z))(D_h(y)+u_h(y)).
\qquad (9)
```

Indeed (7) kills the added term on $A$ when comparing $x,z$. Outside $A$ the selector changes vanish, and on $A'$ the corrected slopes vanish. This is the role of the quantifiers. The auxiliary fixing could have destroyed every useful path projection on the smaller set, but (9) still holds on the pre-round rectangle. [Stars.lean](Stars.lean) checks the addition of the inactive comparisons, conservation after fixing and recovery on the discarded set.

The common graph $`U_0`$ is a forest, retaining isolated vertices. For each projected path row privately choose one extension in $X$. The other blocks in that extension need not be independent. Bob knows the entire first term of (9) and each multiplier $`D_h(y)+u_h(y)`$. The set of at most $K$ possible terminal vertices is public. For every input the defect vector $f$ has odd total, is zero off this set and still satisfies the original list guarantee.

* Bob can compute the total on each component since the edge terms cancel. He sends the index of one component of odd total among components containing terminals, in at most $`\lceil\log_2 K\rceil`$ bits.
* In a current tree of odd total with at least two terminals, choose a public vertex whose deletion leaves at most half the terminals in each branch. Such a vertex exists by walking into a branch with more than half as long as there is one, which never immediately reverses. Alice sends at most $`\Delta`$ change bits in (9) for incident tree edges. Bob can compute the value at the vertex and each branch total by cancellation. Any edges cut at earlier steps already have known contributions. In $`\lceil\log_2(\Delta+1)\rceil`$ bits he names an odd part, either the vertex or a branch. A single remaining terminal must be defective. At most $`\lceil\log_2 K\rceil`$ splitting steps are needed.
* At the resulting vertex, restrict its list to the active block and path. Test all these candidate transitions publicly. Each costs at most $`2\log_2 q`$ Alice bits for its adjacent addresses and one Bob bit for validity. The first passing name is a common leaf output. This also covers the virtual endpoints.

Thus on the projected rows of density at least $1/4$ against all path tables we have a deterministic protocol of depth at most

```math
c\lceil\log_2 K\rceil +\lambda(16d+3)
\ \le\ c(u+2)\log_2 L+\lambda(16d+3)
\ \lt\ (d/2)\log_2 L .
```

We used $`K\le L^{u+1}`$, $`d\ge4c(u+2)`$ and $`\log_2 L\ge128\lambda`$. This contradicts [the path lemma](path.md), whose lower bound is greater than or equal to $`(d/2)\log_2 L`$. Therefore $`|U_0|\ge g`$.

## Total price

Let $`e\in\{0,1\}`$ denote the surviving increment in dimension over the projection of the old space at the end of a round. The new dimension is $l-b+e$. All repairs together cost at most $b+1$ deficiency bits, since their dimension losses total at most $b+1$. If case 1 ends with $e=0$, some repair occurred. Its dimension loss was at least two, so $`b\ge1`$. The disappearance of a newly added vector by itself cannot pay for such a repair.

Telescoping from the zero space gives $`\sum e=\dim V_{\mathrm{final}}+\sum b\le B(H)`$ by (8). Thus there are at most $2B(H)$ rounds of case 1, counting the surviving increments and the rounds with an old loss. There are at most $`|E(H)|/g`$ rounds of case 2 since their discarded sets are disjoint. This holds for every finite prefix. Each round is available while $`\delta\lt 2m`$, so the procedure reaches that threshold in finitely many rounds. With $R$ rounds, the initial cost at most $m$ and (8) give

```math
m\le (\Delta K+1)R+\sum b
\le (\Delta K+2)(2B(H)+|E(H)|/g).
```

This proves (5). On the specified families both terms in the last parenthesis are $`O_\Delta(v/\log_2 v)`$. It suffices to handle $`a\le(\log_2 v)^{u/(2u+2)}`$, since otherwise (4) already holds. Here $`K=O_{\rho,\Delta,\lambda,u}(a^{1+1/u})=O(\sqrt{\log_2 v})`$, so the assumed minimum order condition suffices eventually. By (5),

```math
n=O_{\rho,\Delta,\lambda,u}\left(\frac{v\,a^{1+2/u}}{\log_2 v}\right).
```

Since $`n\ge v/a`$ we have $`a^{2+2/u}=\Omega_{\rho,\Delta,\lambda,u}(\log_2 v)`$. Hence eventually $a=v/n$, giving (4).

The estimates are unconditional hand deductions using the stated matroid theorem. In particular they do not invoke a lifting lower bound for any alphabet. For the promised-circuit application one still has to distinguish the cost of importing a comparison from the actual minimum.
