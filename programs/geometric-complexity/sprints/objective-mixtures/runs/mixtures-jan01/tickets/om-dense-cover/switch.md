# A small body passes the direction test on every prescribed fiber

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author counterexample to sufficiency. Work in [the same common-winner triple family](order.md#1-prices-and-contacts), with the [first observations and scaling](fiber.md#1-the-first-observation-and-statement) at `f961d0115314dbc7ec023047331db658a7375bcd`. This proof uses the precursor labels and probabilities only through the actual nonnegative triangle laws. There is one polytope for a given size, independent of which measurements are later taken.

**Theorem.** For every sufficiently large even $N$, one edge body $R$ of cost $`O(N^2\log N)`$ has the following properties on **each** prescribed fiber of that test. These include arbitrary admissible weights of the entire perfect matching, every singleton and the extra measured edges $J$ of maximum degree $`N/200`$. Put $`p=\binom N2`$.

1. Suppose $M$ spaces in the quotient by the observed readings cover the directions of edges on actual maximizing faces on the fiber. Even if the spaces are chosen separately after all measurements, at least one has codimension
```math
                            O(N\log N+\log(2M)).                      \qquad (1)
```
   This holds just for edges at real switches between the two pieces of the body. For polynomial $M$ the deficit is smaller than the necessary upper bound in [the fiber test](fiber.md).
2. On that same fiber some vertex admits at least $`\Omega(N^3/\log^3 N)`$ distinct signed patterns, with four-atom changes preserving all the readings. On the whole price family $`H(R)=\Theta(N^3)`$.

Thus an inexpensive lift can have sufficiently many directions even on every such fiber and still fail the actual contact test. This is a scope limit on the inference from direction counts. A different body could have a smaller contact count.

## 1. Two permutation hulls

Let $`K=\lceil 50N\ln N\rceil`$ and $`r=\lfloor p/2\rfloor`$. Take $N$ large enough that $`K\lt p/10`$. Index levels by **decreasing** weight rank. For $`i=1,\ldots,p`$ put $`b_i=3(p+1-i)`$, $`a_i=b_i+d_i`$, where

```math
 d_i=
 \begin{cases}
  0 & i\le K,\\[0pt]
  -1+1/(128p) & i=r,\\[0pt]
  1 & i=r+1,\\[0pt]
  N^{-15}2^{-i} & \text{otherwise}.
 \end{cases}
```

Both level vectors are strictly decreasing. Let $R$ be the convex hull of their two permutation hulls on the $p$ edge coordinates. Each has a [sorting network formulation](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) with $`O(p\log p)`$ inequalities using [AKS](https://doi.org/10.1007/BF02579338). The comparator proof works for any distinct levels. By taking two copies, scaling each sorted output list by its own nonnegative mass and requiring these masses to sum to one, their summed inputs give a lift of the hull at the same order. At zero mass all wires in that copy are forced to zero by working backwards. Hence the support difference, first piece minus second, is exactly

```math
                              \sum_i d_i W_{(i)},                    \qquad (2)
```

where $`W_{(i)}`$ are the actual edge masses in decreasing order. Swapping an inverted pair proves the order rule. At strict positions each maximizing permutation has the same coordinates. At ties all permitted orders attain support.

## 2. Freeing almost all the unmeasured edges at once

We construct laws for the **given** observation $F$ of [the fiber test](fiber.md#1-the-first-observation-and-statement), retaining its notation $`s_i,p_e,r_e,J,P,\delta`$. All masses sum to $N$. We want independent very small frequencies on a set $G$ of unmeasured edges, with almost all other frequencies fixed or much larger.

**Hubs.** Choose at most $`\lceil 3\ln N\rceil`$ labels so that every pair has a third label among them adjacent to neither endpoint in $`J\cup P`$. Exclude the endpoints too. At most $`2N/200+4`$ labels are forbidden, so independent uniform choices fail on some pair with probability at most $`p(0.02)^{\lceil3\ln N\rceil}\lt1`$. Add the labels of one triple $f$ with no measured edges, which exists by the degree bound. Denote the resulting set by $C$. For each pair fix a permitted hub. For each edge of $J$ put exactly $`r_e`$ on the triangle through its hub. Put the remaining unmatched mass $`\delta-\sum_{e\in J}r_e`$ on $f$. At this point these are the only unmatched atoms.

**Sparse matched contributions with a reserve.** Distribute $`p_e`$ from each matched pair to third labels, forbidding both endpoints and their $J$ neighbors. The third demand of label $i$ is $`s_i-p_{\{i,P(i)\}}`$ minus its occurrence on the unmatched atoms. It lies in $`[0.99,1.01]`$. Totals agree. Each source or destination forbids at most $`2N/200+2`$ on the opposite side. The allowed bipartite graph is connected, since any two sources have a common destination and every destination is incident.

Fix any spanning tree of allowed arcs. Preassign $`\zeta=1/(128N^2)`$ on each tree edge. The remaining supplies and demands are in $`[1.98,2.02]`$ and $`[0.98,1.02]`$ respectively. They can be met on the allowed arcs with cap $`1/8`$ per arc. Indeed for a destination set of size $`t\gt N/2`$ every source can send all its mass there. Otherwise each destination has permitted source mass at least $`0.9N`$ for large $N$. As in [the allocation argument](fiber.md#3-a-positive-tight-law-at-the-exact-observation), a source of mass $q$ with $u$ allowed destinations in the set contributes capacity at least $`qu/\max(17,t)`$. Summing gives at least $`0.9Nt/\max(17,t)\gt 1.02t`$ for $`1\le t\le N/2`$. The prefix separation proof there applies.

Take an extreme allocation. At most $`8N`$ arcs are saturated and the positive unsaturated arcs form a forest, since alternating along a cycle would allow variations of both signs. Including the tree, fewer than $`11N`$ arcs suffice. Let $S$ contain the two cross edges of every triangle used by these arcs. There are at most $`22N`$ such edges.

**The free set.** Start with all unmeasured edges outside $S$ and not incident to $C$. For each of these edges plan to put mass on its triangle through the assigned hub. If a hub-to-label edge is used by exactly one surviving plan, delete that plan and repeat. At most $`|C|N`$ plans are deleted since the edge that caused a deletion is never used again. The surviving set $G$ satisfies

```math
                  |G|\ge p-N/2-|J|-22N-2|C|N .                     \qquad (3)
```

In particular $`|G|\gt 0.9p`$ for all sufficiently large $N$. Each used hub edge now occurs in at least two of the plans. No planned triangle contains any other edge of $G$ or any measured edge.

Put $`\alpha=\delta/N^6`$. Give the planned triangles **independent** masses in $`[\alpha,3\alpha/2]`$ and subtract their sum $z$ from the mass of $f$. This sum is at most $`3p\alpha/2`$, well below $`\delta/2`$. The changes of third demands have sum zero and total positive part at most $`3z`$. Restore the demands using only the spanning tree, keeping every source total unchanged. In a tree the required adjustment on an arc is, up to sign, the demand change on one side after deleting it. This follows by summing vertex equations on that side, or by successively satisfying leaves. Each adjustment has magnitude at most $`3z\lt\zeta/2`$. The reserve ensures feasibility for all choices.

The resulting unmatched entries are less than one. At most two matched sources can contribute to such an entry, each by one arc of mass at most $`1/8+2\zeta`$, and unmatched mass is $`\delta`$. Each entry on $G$ equals its prescribed mass. Every entry off $G$ is fixed or stays **strictly above** the whole interval. Indeed a tree contribution is at least $`\zeta/2`$, the residual atom on $f$ has mass at least $`\delta/2-z`$, and a used hub edge gets at least $`2\alpha`$. All other contributions are constant. Moreover fewer than $K$ entries can exceed $`\delta`$, since any such entry lies in $`P\cup S`$. All these statements concern whole boxes of admissible laws with the same observation.
## 3. An actual switch for each permutation

Choose an open subinterval $I$ of $`[\alpha,3\alpha/2]`$ of length at least $`\alpha/(4p)`$ avoiding every fixed entry outside $G$, by the largest gap. Now put every member of $G$ strictly in $I$, with any prescribed order. The ranks occupied by $G$ are a consecutive interval independent of the order, containing $`r,r+1`$ since $`|G|\gt0.9p`$.

In (2) the contribution of positions other than $`r,r+1`$ lies in $`[0,pN^{-15}\delta]`$ since the top $K$ entries have coefficient zero. This is less than $`\alpha/(128p)`$ for sufficiently large $N$. The remaining contribution is

```math
          W_{(r)}/(128p) - (W_{(r)}-W_{(r+1)}).
```

Keeping the prescribed strict order, the median gap may be smaller than $`\alpha/(256p)`$ or greater than $`\alpha/(8p)`$. All other members of $G$ fit strictly on their respective sides. Thus the two signs of (2) are attainable. Interpolate the two legal laws. All the strict positions in $G$ persist and the difference crosses zero. On $G$ the two sets of maximizers have fixed distinct restrictions, differing exactly by the permutation of the indicated $d$ levels.

At such a tie the face of $R$ is the convex hull of the two maximizing faces of the pieces. Their restrictions on $G$ are two distinct points. Each face is exposed inside the combined face by an additional linear form on $G$ separating these two points. The vertex-edge graph of the combined face is connected, so an actual edge joins the two sets. For instance, increasing a linear form with a unique maximizing vertex along incident edges connects every vertex to that one, by generation of the tangent cone by incident edges. This edge is also an edge of $R$. Its direction, oriented from the second set to the first, restricts on $G$ to the required permutation of the levels $d$. This argument allows all ties on other slots. It uses no equality between a pair of chosen representatives as a substitute for an edge.

**Cover count.** Lift each space in the question to its inverse image under the quotient by $U$. A space of codimension $h$ gives a space of the same codimension in $`\mathbb R^p`$, containing all the measured edge coordinates. Remove the $`N/2+|J|`$ individually measured coordinates. The codimension does not decrease. Further restriction to $G$ loses at most $`22N+2|C|N`$ in codimension by (3). Fix the assignments at ranks up to $K$ in $G$ and remove these coordinates too, losing at most $K$ more. At every remaining position the numbers $d$ are distinct.

For a linear space of codimension $j$ on these last coordinates, a uniformly random permutation of the remaining levels lands there with probability at most $`1/j!`$. Fix all entries outside any $j$ pivot coordinates. At most one completion satisfies the independent equations and the $`j!`$ remaining orders are equally likely. Since all permutations occur, a union bound implies that at least one such projected space has $`j!\le M`$. This proves (1) by $`j!\ge2^{j-1}`$ for $`j\ge1`$. In particular the argument gives many genuine edge directions after the first observations have been fixed.

## 4. Many common contacts on the very same fiber

For sufficiently large $N$ take $`m=\lfloor N/(2\cdot10^5\ln(32N))\rfloor`$. Use just events 1–3 and the positive tight law of [the fiber proof](fiber.md#2-a-placement-that-also-meets-the-frequency-constraints). We do **not** invoke the direction-cover premise there. Write $A$ for the span of the tight triple indicators. The motion space of that positive law within the fiber is $`A\cap\ker F`$.

A linear comparison constant on those motions has coefficient array in $`A^\perp+U`$. On pairs outside $`P\cup J`$, every such array $E$ has the following property. If $i,i'$ are in the same signed class then

```math
            E_{ij}-E_{i'j}-E_{ik}+E_{i'k}=0                           \qquad (4)
```

for any four distinct labels with all four edges unmeasured. This follows from the identical rows away from these labels in [the opposite-copy identity](erasure.md#3-a-small-space-of-invisible-changes) and the additive singletons.

Every comparison of an unmeasured edge to any other edge fails (4) on some four positions. Indeed keep the first edge $ij$, choose $`i'`$ in its class away from the forbidden neighbors of $j$, and choose $k$ avoiding forbidden neighbors of both $i,i'$. Avoid any new endpoint of the second edge in those choices. Event 3 and the degree bounds suffice. At a generic tight law in the fiber the unmeasured entries are therefore all strict, including against the measured entries. Remaining ties are fixed throughout the fiber.

Fix this order, breaking any fixed ties once. The difference array $d$ in this order also fails (4). To see this, discard the measured edges, the top $K$ positions and the two median positions. At least half the physical labels retain more than $`3N/4`$ neighbors for sufficiently large $N$, since the number of deleted edges is at most $`N/2+N^2/400+K+2`$. Two such labels $i,i'$ are in the same signed class by the class count, and two common neighbors give $j,k$. The four retained levels are distinct multiples of distinct powers of two with the **same** prefactor $`N^{-15}`$. They cannot have zero alternating sum by uniqueness of binary digits. Hence (2) is nonconstant on these motions. A further generic tight choice within the same order makes it strictly nonzero.

The [four-atom changes](fiber.md#4-why-all-four-atom-changes-stay-on-a-common-face) now give every pattern with $F$ preserved. All the order comparisons and the winning branch remain fixed, so a single actual vertex wins throughout. This gives the claimed count on every fiber.

For the global cubic bound use two copies of each sign on $`\lfloor N/4\rfloor`$ bits and put any spare labels on these signs too. No first measurements are needed for this assertion. Every edge order can be made strict at a generic positive tight law, since every edge has at least two choices of third label making it tight. In the annihilator of the tight list, every value appearing on an edge appears on another edge, by [the same identity](erasure.md#3-a-small-space-of-invisible-changes). In particular even if a same-sign pair has only two copies on its side, the opposite sign gives the same within-sign value. The unique negative entry of the ordered $d$ array precludes membership in the annihilator. Thus a generic choice also fixes the branch strictly. Perturb by mixing a sufficiently small positive mass of any one pattern into this background. All $`4\binom{\lfloor N/4\rfloor}3`$ patterns share one winner.

The two-piece example has a simple comparison after its raw order is known. It shows that even near-full direction rank on every measured fiber cannot suffice to certify low $H$. A lower argument controlling the cost of the remaining adaptive choices could still apply.
