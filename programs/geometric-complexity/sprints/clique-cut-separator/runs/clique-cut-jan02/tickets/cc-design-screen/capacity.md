# When paying for a lower bound forces exact child moments

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [Lean](Capacity.lean) · [checks](capacity.py)

**Decision.** Separating affine and quadratic costs forces an exact conditional update on **every** parent, even with signed child coefficients, no prescribed reveal weights and variable child sizes. A more permissive bill allowing cancellation within each child still forces exact recovery at normalized total if charged for every label. The final example keeps the same total, charges only misses after a paid screen, omits one whole reveal and changes moments. All costs below are for a single comparison. Recursive histories require their own bound.

## Two comparison tests

Use [the signed grid](../../../../MODEL.md#the-registered-test) after decoding both fields, vetoing negative entries and accepting zero. At positive mass normalize as usual. There are $`s\ge3`$ slots and $k$ labels. For each reveal $i$ allow a multilinear quadratic on the remaining labels,

```math
            q_i(T)= c_i-\sum_{j\in T}a_{ij}
                        +\sum_{\{j,l\}\subseteq T}B^i_{jl}.
```

Evaluate at $`T\setminus\{i\}`$ even when $`i\in T`$, taking repeated indices zero. Use unordered pairs with distinct endpoints. A missing reveal has all coefficients zero. Coefficients and the way children are split or pooled can depend on all input bits. A sign proof must of course certify every used child on its required domain. The obstruction below does not assume one gets that test for free.

For all cuts $T$ there is an exact identity

```math
         sF(T)=\sum_{i\notin T}(h_i-z(i,T))+(s-2)z(E(T)).          \qquad (1)
```

It follows by summing degrees. Thus a sufficient comparison for $`sF(T)\ge\sum_{i\notin T}q_i(T)`$ on a surviving family is

```math
      \sum_{i\notin T}[q_i(T)-h_i+z(i,T)]_+\le(s-2)z(E(T)).          \qquad (2)
```

Here $z(i,T)$ omits the diagonal. This also implies the corresponding bound for **every subset** of the misses on [aligned repeated tails](guarded.md#the-position-screen), by taking only those charges. Two ways to cover (2) without distinguishing which labels hit are the following.

* **Separate costs.** Require

```math
       c_i+\sum_{j\ne i}[z_{ij}-a_{ij}]_+\le h_i,\qquad
       \sum_{i\ne j,l}[B^i_{jl}]_+\le (s-2)z_{jl}
                       \quad (j\ne l).                             \qquad (3)
```

This pays the worst affine deficit per child and the worst simultaneous positive demand per pair. It leaves the child sign proof free to use the screened domain. The comparison itself works whether or not a cut was screened.

* **Joint costs.** Allow all cancellations inside each bracket in (2) but sum the positive parts over **all** labels, on all cuts. This is weaker than (3). No cheap decision for this general test is assumed here.

Neither comparison requires a genuine child. Write $`A_i=\sum_j a_{ij}`$ and $`B_i=\sum_{j\lt l}B^i_{jl}`$. The only initial moment condition for our scalar obstruction is

```math
              D_i=2 B_i-(2s-3)A_i+(s-1)^2 c_i\ge0.                 \qquad (4)
```

For a weighted mixture of masks of any sizes this is the weighted mean of $`(|M|-(s-1))^2`$. More generally define the symmetric matrix with top row $`(c_i,a_i)`$ and lower block with diagonal $`a_i`$ and off-diagonal entries $`B^i_{jl}`$. Its evaluation on $`(-(s-1),\mathbf1)`$ is (4). Thus positive semidefiniteness suffices. All scalar deductions below require just (4).

## Collapse without an assumed total

Under (3) and (4), put $`e_i=h_i-c_i\ge0`$ and $`d_i=A_i-(s-2)h_i-c_i\ge0`$. The latter bound follows from the first inequality of (3) by taking every affine difference. Then

```math
       2B_i-(s-1)(s-2)h_i
                   = D_i+(2s-3)d_i+(s-2)^2e_i .                    \qquad (5)
```

The sum on the left is nonpositive by the pair capacities and the parent total. Every term on the right is nonnegative. Thus all vanish, and **every positive reveal is required**. The first inequality of (3) now gives $`a_{ij}\ge z_{ij}`$ with equality in total. The second is tight on every pair and no negative entry can have been dropped. In particular

```math
    c_i=h_i,\qquad a_{ij}=z_{ij},\qquad B^i_{jl}\ge0,\qquad
           \sum_i B^i_{jl}=(s-2)z_{jl}.                             \qquad (6)
```

If the child matrices are positive semidefinite, the zero in (4) forces the entire vector into the kernel, by varying in each coordinate in the quadratic form. Therefore $`\sum_{l\ne j} B^i_{jl}=(s-2)a_{ij}`$. Dividing by $`h_i`$ where positive gives precisely a normalized size $s-1$ state, with the [usual conditional means and aggregate pairs](../../../../MODEL.md#conditioning-and-a-terminal-cut-test). Zero weights have zero coefficients by the same row identity. For actual mask mixtures every positive atom has exactly $s-1$ labels. The result does not force a symmetric triple law, individual hidden probabilities, or a full recursive proof. With only the scalar test one obtains (6) and the exact totals, without a claim about individual child degrees.

## Collapse with cancellation allowed

Assume instead the joint costs, (4), and $`\sum_i c_i\ge s`$. The empty cut forces $`c_i\le h_i`$, hence equality throughout. Discarding the positive-part operation gives a nonnegative slack on the entire Boolean cube. Evaluate its expectation for independent label inclusion with probability $p=2/(2s-3)$, strictly between zero and one. Its value is

```math
 \begin{aligned}
    p\sum_i(A_i-(s-1)h_i)
        +p^2\sum_i\left(\frac{(s-1)(s-2)}2 h_i-B_i\right)
            &=-\frac{p^2}2\sum_i D_i\le0 .
 \end{aligned}                                                      \qquad (7)
```

This is a proof average, with no random step in the witness. The distribution has full support. Thus every $`D_i=0`$, every slack vanishes pointwise, and every bracket was already nonnegative before taking positive parts. At singletons the right side of (2) vanishes, so each bracket is zero there, giving $`a_{ij}=z_{ij}`$. At doubletons (6) follows. The same matrix argument recovers the degree constraints when applicable.

Unlike (1), (7) uses an **all-label** certificate on every cut. Substituting an expectation over just the surviving cuts, or omitting hit labels, need not give its conclusion. In particular (7) is consistent with the whole-layer saving in [the layer check](aligned.md#why-average-over-the-whole-layer-first).

## Without even the scalar condition on grouped sources

There is a different proof under (3) on the [one-per-group inputs](aligned.md#setting-and-conclusion). It needs child sign validity on all cuts but allows arbitrary signed quadratics without (4). For reveal $i$ in group $J$, every other group $G$ has $`z(i,G)=h_i`$. Internal pair capacities there are zero. Hence $`0\le q_i(G)\le c_i-a_i(G)`$ and the positive affine differences over $G$ cost at least $`h_i-c_i`$. Summing over $s-1$ such groups in (3) forces $`c_i=h_i`$, $`a_{ij}\ge z_{ij}`$ and equality for $j$ outside $J$. All internal child pairs within $G$ vanish.

Fix $x$ outside $G$ in group $H$. For $i$ outside both groups, validity at $`G\cup\{x\}`$ gives $`B^i(x,G)\ge a_{ix}=z_{ix}`$. As $i$ varies outside $G,H$, the sum of the latter is $`(s-2)h_x`$, the **whole** positive capacity from $x$ to $G$. Consequently every such inequality is tight, all those entries are nonnegative and all capacities are saturated. For reveals $i$ in $H$ other than $x$ the same test gives $`B^i(x,G)\ge a_{ix}\ge0`$, although there is no remaining positive capacity. Thus $`a_{ix}=0`$ and these entries vanish. Switching the roles of the groups handles reveals on either side. For two remaining labels of $J$, adjoining both to any other full group forces their internal coefficient nonnegative and hence zero as well. This proves (6) and the individual degree identities directly. A screen removing those child obligations is a genuine change to this last argument.
## A classification for one independent draw per cell

As an application, allow each reveal to choose any partition of its remaining labels, use independent draws of **at most** one option per cell, and take any nonnegative total weight. Require (3). This gives a smaller-law proposal with no assigned layout or size at the outset. On a one-per-group parent, it succeeds exactly for mixtures of independent group choices on disjoint support components. The same result holds under the normalized joint test. This statement allows a different product law per reveal. A mixture of products at a single reveal can evade it.

In fact (6) and (4) force each positive child to choose exactly $s-1$ labels. It puts unit singleton mass in every other group and has no pairs within one group. All positive options of one such group must lie in a single cell, since otherwise two of them could occur together. That cell is saturated, so distinct groups use separate cells.

Discard zero labels. For distinct groups $G,H$ write $`K_{GH}(x,y)=z_{xy}/h_x`$ for their stochastic transition. The aggregate pair identity becomes

```math
          (s-2)K_{GH}=\sum_{L\ne G,H} K_{GL}K_{LH}.                 \qquad (8)
```

Indeed the contribution of a reveal $i$ in $L$ to a pair $x,y$ is $`z_{ix}z_{iy}/h_i`$. Fix $H$ and $`y\in H`$. On all other groups the function $`x\mapsto K_{GH}(x,y)`$ is an average of its neighbors, choosing another group uniformly then using its transition. Adjacency means strictly positive pair, so support is undirected. On any connected component outside $H$, a maximum propagates to all neighbors. Thus adjacent options have identical conditional distributions on every third group.

In the full support graph each component meets every group. To prove completeness between distinct groups, first shortcut any two-step path through three different groups using that conditional equality. A shortest path with no such triple alternates between two groups. A neighbor of the first vertex in any third group is then adjacent to the whole path, again supplying the shortcut for endpoints in distinct groups. Thus the graph outside a given group within one component is connected. All other options there have one common transition into that group. If $`\rho`$ is the singleton mass of this component in one group, it is the same in every group by summing joint pairs. The transition to $y$ there is $`h_y/\rho`$. In particular the joint mass between distinct groups in a component is $`h_xh_y/\rho`$.

Conversely choose a component with probability $`\rho`$ and make independent choices with these conditional means. These laws match all pairs and meet (3), including on every rare component. The recognition test needs no supplied grouping. Delete zero rows, find connected components by Boolean transitive closure, and within each test that equality or lack of adjacency partitions the labels into exactly $s$ classes. Check common mass and the stated products across classes. A success exhibits the law just constructed. A failure on a one-per-group parent excludes every independent-cell proposal with either of the two comparison tests. The argument is about the [conditional design](../cc-design/correction.md), distinct from a lower bound for arbitrary lifts.

## A normalized escape that charges only misses

Return to (2). Use the uniform size $s$ law on $k=3s$ labels. Every singleton has mean $h=1/3$ and each pair value is $z=h(s-1)/(k-1)$. A paid screen recognizes those entries by equality. All cuts of size $`t\le3`$ satisfy $`h(T)\le1`$ and have nonnegative loss including the boundary. For the other cuts start with the true conditional law on each miss, weighted by $h$. Its pair charge in (2) and its loss are

```math
    \beta=h\frac{(s-1)(s-2)}{(k-1)(k-2)}\binom t2,\qquad
    f=h-tz+\beta .
```

The base demand is $`(k-t)\beta`$ and the budget is $`(k-2)\beta`$. At $`t\ge4`$ and a miss we have $`0\le f\le\beta`$, since $`t(s-1)\ge k-1`$.

Delete one reveal entirely. Transfer its whole mass $h$ to a different label. For the added portion there use $63/64$ times that label's true conditional and $1/64$ times **any** one size $s-1$ mask avoiding it. The original portion there is unchanged. If this label is missed, write $`f_*`$ for $h$ times the fresh mask loss. It satisfies

```math
      f_*\le h\left(1+\binom t2\right)\le64\beta ,
```

since the pair fraction in $`\beta`$ is at least $1/28$ for $`s\ge3`$. If the transferred-to label is hit there is no added charge. The old deleted label, even when missed, now costs $`[tz-h]_+\le\beta`$. The extra bill is at most $`(63 f+f_*)/64\le(t-2)\beta`$, which fits the unused capacity. At $t=k$ there are no misses. This proves (2) simultaneously, so the normalized missed lower bound is valid and can be strict. For example take $`s\ge4`$ and a four-label cut containing the receiving label. The original spare is positive and nothing is added there. After dividing by $s$ the weights total one.

The receiving child has changed means. For any pair through the receiving label and away from the deleted one, the aggregate loses the deleted contribution and gains none, since neither replacement there can include its own reveal. The exact aggregate identity also fails. Thus paying the surviving bound while dropping hits genuinely escapes (5) and (7). The uniform array has a simpler direct test too. This construction isolates the quantifier difference without claiming wider coverage.

## Physical costs and checks

For (3) the comparison alone takes $`O(k^3)`$ additional linear inequalities, using one nonnegative upper bound per positive part with one further inequality against its argument. Scale all coefficients together into original mass units and clear denominators by $s(s-1)$. Input pairs are affine in the signed bits, even with cancellations. No products of unknowns are used. This count excludes any cost of supplying or certifying the children. Equations (4) are linear in the coefficients as well. The positive semidefinite argument is an implication when the premise holds. No semidefinite membership test on free variables is charged as an LP. The stronger joint test is a logical obstruction independent of how its cost is paid.

The explicit product and uniform branches on the registered input use deterministic comparisons, including gate-forced class labels or a fixed choice of two distinct reveals and a fixed avoiding mask. A loose $`O(k^6(w+\log k)^2)`$ gate bound at field width $w$ suffices for support closure, class tests, mass totals, integer cross multiplication, and the count bounds above. All intermediate integers have $`O(w+\log k)`$ bits, as products have bounded depth after summing entries and the uniform ratios use polynomial-size integers. The gate descriptions and any unequal-label lists are generated by nested index loops in polynomial bit time. Use four inequalities per AND, NOT and the output by equations, and the $2N$ cube bounds once. The child product and uniform laws terminate directly by their specified independent choices or subset counts. No enumeration of their atoms or further branches is used.

Run `python3 -B capacity.py`. It checks 5,796 instances of the two scalar identities and 97,326 surviving size and pure-hit combinations for $`3\le s\le52`$. Four product controls use four two-option groups and four compulsory pads, with unused zero rows understood. Mixing independent fair bits with four equal fair bits gives a connected support through the pads. Every positive correlation tried fails (8) through a capacity violation, while the product passes. [Capacity.lean](Capacity.lean) checks the slack identity, the full finite-sum rigidity inference, the density identity and the transfer estimate. The model-to-inequality steps, support classification and all coverage claims are mathematical deductions outside Lean.
