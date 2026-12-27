# How many times must a table cell occur?

**Candidate unconditional tail bound.** In the [full model](subspace.md), for each source cell $`(e,j)`$ let $`w_{e,j}`$ count host edges where that cell occurs in the difference of the two linear parts. No restriction is imposed on how many cells occur together on a host edge or on which addresses its selector reads. For any real $`C\ge1`$, suppose that except on at most $`\rho n/48`$ source edges there are at least **three** letters with $`w_{e,j}\le Cg`$. Then

```math
N\ge c_\rho\,ng/\log_2(2+C). \qquad (1)
```

Thus even arbitrary dense differences still cost $`\Omega_{\rho,C}(ng)`$ if each cell occurs on at most $`Cg`$ host edges. The [matrix equivalence](proof.md) is a separate statement. We do not assume any bound on binary ranks of high-girth graphs here.

The quantitative consequence when $`ng/N`$ is large is that at least $`\rho n/48`$ source edges **each** have at least $`M-2`$ distinct cells occurring on more than

```math
g\,2^{c'_\rho ng/N} \qquad (2)
```

host edges apiece. In particular, if the **average** number of cells per difference is at most $`2k`$, then

```math
N=\Omega_\rho\left(\frac{ng}{\log_2(2+k/M)}\right).
\qquad (3)
```

This replaces the earlier linear loss in the sparsity by a logarithm, and permits an average constraint. It also improves the [common-subspace result](subspace.md) to (3) when the residual differences average at most $`2k`$ cells and the set $Q$ of source edges hit by changes of the dense part has size at most $`\rho n/48`$. In particular this holds under the original uniform residual support bound and $`rk\le\rho n/432`$ for $`k\ge1`$. In this last application $k$ bounds residual costs and $M$ is the full source alphabet.

## Cycle dimension at the scale of a support

For a simple subcubic graph with $m$ edges and girth at least $g$, write $`a=m/g`$. The dimension of its binary cycle space satisfies

```math
\beta\le 129\,a\log_2(2+a). \qquad (4)
```

For $`m\lt g`$ it is zero. Otherwise remove isolated vertices and peel leaves, which preserve cycle dimension. Cycle components account for at most $a$. In the other components suppress all chains of degree-two vertices, weighting the resulting edges by their lengths. The resulting cubic multigraph may have parallel edges and loops. Let $h$ be its number of vertices. Its cycle dimension is at most $h$ since it has $`3h/2`$ edges and each component has at least two vertices. It suffices to consider $`h\ge2`$.

Choose a uniformly random directed edge, counting both orientations of loops, and then at each step choose uniformly between the two edges going forward without immediate reversal. Uniformity on directed edges is stationary because every directed edge has two predecessors. For $`r=\lceil\log_2(2h)\rceil+1`$ edges, the expected total length is at most $`2rm/(3h)`$. At least half of the $`3h\,2^{r-1}`$ walks have length at most $`4rm/(3h)`$, giving more than $`h^2`$ such walks. If twice that length bound were below $g$, all would expand to simple paths, uniquely determined by their ordered pair of ends. Indeed a nonbacktracking repeat gives a cycle, and two distinct simple paths between the same vertices give one in their union. This is impossible. Thus

```math
h\le (8/3)ar\le 8a\log_2(2h).
```

If $`x=h/a\ge128`$, use $`\log_2 x\le x/16`$ and $`\log_2(2a)\le2\log_2(2+a)`$ to get $`x\le32\log_2(2+a)`$. For smaller $x$ use $`x\le128\log_2(2+a)`$. Adding the cycle components proves (4).

## Fixing all selectors on one support

We may assume $`N\lt ng`$ and sufficiently large $g$ in terms of expansion. The other cases use $`N\ge n`$. Select three letters satisfying the hypothesis on each nonexceptional source edge. Fix the addresses of the exceptional edges arbitrarily. For the rest start with the full product of these triples. There is no requirement that the triples on different edges agree.

Maintain the uniform distribution on a set $X$ of available rows, a fixed address set $F$ initially consisting of the exceptions, and the projection bound

```math
\Pr[x_I=y]\le (2/5)^{|I|} \qquad (I\subseteq E(G)\setminus F).
```

Until $`|F|\ge\rho n/24`$, equation (6) of the [marked argument](proof.md#keeping-enough-address-choices) with the zero space supplies a cell on an unfixed edge with at least $`\alpha_\rho g`$ occurrences on host edges whose selectors are nonconstant on $X$. Denote this set of occurrences by $S$, with $`m=|S|\le Cg`$. The path test uses only these three available letters per edge and the original affine identities. All other letters on these edges may have their table cells set to zero.

Fix the address of the chosen source edge to a different letter of probability at least $`3/10`$ and add this edge to $F$. On the restricted rows the selected coefficient of the chosen cell has sum zero at every vertex because it is unaddressed. In comparing with any one of these rows the fixed terms cancel. Thus every vector of changes of the selectors on $S$ is even at every vertex. There are at most $`2^{\beta(S)}`$ patterns of these selectors, where $`\beta(S)`$ is the cycle dimension of the graph on these host edges. Keep a largest class. All selectors on $S$ are now fixed and can never enter a later support set. This is the reason a cost in **physical edges** is available despite arbitrary overlap among the original table columns.

Repair any violation of the projection bound by fixing the violating pattern and adding those source edges to $F$. As in the [density calculation](proof.md#keeping-enough-address-choices), fixing the first address costs at most one bit of deficiency and the selector choice costs at most $`\beta(S)`$ bits. Each further address fixed in repairs decreases deficiency by at least $`\lambda=\log_2(6/5)`$ per address. Initial deficiency relative to the unfixed product is zero. The procedure terminates because every step adds at least one address. Across all steps the supports $`S_i`$ are disjoint, hence

```math
R\le\frac{N}{\alpha_\rho g},\qquad
\sum_i\beta(S_i)\le129\,\frac{N}{g}\log_2(2+C)
```

for $R$ steps by (4). We must add at least $`\rho n/48`$ addresses after the initial exceptions. Consequently

```math
\rho n/48\le R+\frac{R+\sum_i\beta(S_i)}{\lambda}.
```

This proves (1). The argument counts binary cycle dimension only on the **newly fixed** support in each step.

## Inverting the estimate

Put $`u=ng/N`$. For sufficiently large $u$, take $`C=2^{c_\rho u/2}`$. Then $`\log_2(2+C)\lt c_\rho u`$, contradicting (1) if its hypothesis holds. Thus more than $`\rho n/48`$ edges have at most two cells with at most $`Cg`$ occurrences. This gives (2). It implies

```math
\sum_{e,j} w_{e,j}
\ge \frac{\rho}{48}\,n(M-2)g\,2^{c'_\rho u}.
```

If this is at most $`2kN`$, then $`k/M\ge(\rho/288)u\,2^{c'_\rho u}`$ since $`M-2\ge M/3`$. This gives (3) for large $u$. Bounded $u$ already suffices for (3).

For the common-space version first freeze the dense part outside $Q$ as in the [local calculation](subspace.md#local-calculation). All defects are preserved. A cell outside $Q$ now occurs in a slot difference only at its residual occurrences. To include cases with $`|Q|=\rho n/48`$ exactly, use (1) with exception allowance $`\rho n/32`$ and the same conclusion with a smaller constant. Indeed the proof then requires at least $`\rho n/96`$ extra addresses instead of $`\rho n/48`$. The inversion forces more than $`\rho n/96`$ heavily reused source edges **outside** $Q$, which changes only the constant in (3).

These are hand arguments. The quantitative claim concerns the minimum size of the host used in this separate-map construction. It gives no direct upper bound for a host search problem.
