# All splits on one display containing every binary sum

**Theorem.** Fix $N$ data labels and $p$ positions for splits. Use $`l=\lceil\log_2(N+1)\rceil`$ and

```math
       M=N+1+p\left(1+l+\binom l2\right),\qquad n=2M,\qquad D=n(n+1)/2 .
```

For $`1\le p=O(N/\log^2 N)`$ we have $`N=\Theta(n)`$. There are polytopes $H,P$ with $`C_n+H\subseteq P`$ and

```math
 \mathrm{xc}(H)=O(pN),\qquad |J|=O(pD\log D)=o(n^3),\qquad e=O(D) .                       \qquad (55)
```

Here $`|J|,e`$ count good and exceptional slots of **one all-price system on $P$**. On the following rows it gives the exact numerical table of $`C_n+H`$ on every column from that sum.

1. All primary prices in the small parameter box and all four comparison translates for each pair of groups in the data and reference.
2. For each position, all nontrivial selector splits, all independent orders, and all three child tests [in (39) and (41)](panels.md). A fixed position and test type use the same exceptional support even as the split changes.
3. Positive combinations of tested prices whenever they have a common maximizing sum in $`C_n+H`$.

At each position the price reads only that position's switches and counter. Any list of up to $p$ prescribed splits, placed in distinct positions, admits one **actual maximizing point of $H$** across all their orders, child types, primaries and comparison rows. The placement is part of the price. There is no claim of a common optimizer for all splits at the same position. Every sum has the same column on every row, including at other placements and when it loses.

The theorem concerns the complete tested table. It preserves every tie **among the true sums**. A maximizing face of $P$ can have additional points outside those sums. It does not establish an equality $`P=C_n+H`$ on untested directions.

## 1. Keep the primary comparisons exact

Use ordered physical groups $`(a_i,b_i)`$, with the reference $r=M$. The variables $`x_a,X_{ab}`$ below are the physical singles and unordered products. Reduce bit squares before interpreting any quadratic formula as affine. For any two physical labels $`I=\{a,b\}`$ use

```math
          d_I=x_a+x_b-1,\qquad A_I=1-x_a-x_b+2X_{ab}.
```

On binary words $`A_I=d_I^2=|d_I|`$. The following ordinary polytope $`\mathcal B`$ contains all binary words in their product display.

* Impose unit boxes and $`|d_I|\le A_I`$ for every pair.
* For every original group $I$ and each physical label $k$ outside it require $`|[d_I(x_k-1/2)]|\le A_I/2`$, where brackets denote the affine linearization.
* For each regrouping of the four labels of two original groups into two pairs $I,J$ require $`|[d_Id_J]|\le A_I+A_J`$.

These are $O(D)$ linear inequalities. All hold on words. In any of the tested groupings there are at most two changed groups. For any two of its groups we have $`|[d_Id_J]|\le A_I+A_J`$. For two changed groups this was imposed. With an unchanged group use the second set of inequalities twice, since $`d_J=\sum_{k\in J}(x_k-1/2)`$.

Write $q$ for a primary price in that grouping with cross price $`p_{ij}`$ between groups $i,j$. Let $`I_i`$ denote the physical pair at group $i$. Then on $`\mathcal B`$ the slack to the binary support is

```math
       \sum_i A_{I_i} -\sum_{i\lt j}p_{ij}\big(d_{I_i}+d_{I_j}+[d_{I_i}d_{I_j}]\big) \ \ge\ \tfrac12\sum_i A_{I_i}.                  \qquad (56)
```

Indeed the bracketed sum of three terms is bounded in magnitude by $`2(A_{I_i}+A_{I_j})`$ and $`|p_{ij}|\lt1/(4D)`$. Thus the ordinary relaxation has the exact support, and its maximizers are exactly its points of zero total defect for that grouping. See `unchanged` and `localError` in [Shared.lean](Shared.lean).

For the original grouping write $`\mathcal B_0`$ for its zero-defect face and $`\mathcal B_-`$ for the cut $`\sum_i A_{I_i}\ge1`$. Every binary word lies in one of these two sets. For each original group on $`\mathcal B_0`$ the count is one, the internal product is zero, and $`[N_i x_k]=x_k`$ for every outside label $k$. These identities follow directly from the first two sets of inequalities.

## 2. The switches and the marker

Besides the data and reference, each position has private counter labels as in (38) and one spare group indexed here by $h$. The spare is distinct from all counter labels. Write $`S_i=x_{a_i}-x_{b_i}`$, $`N_i=x_{a_i}+x_{b_i}`$. Take

```math
   L=\sum_{i=1}^M i[S_i(1-N_{\nu(i)})],\qquad \nu(i)=r\ (i\ne r),\qquad \nu(r)=1 ,
```

where group one is a data group. This vanishes on $`\mathcal B_0`$ and its singles are exactly the distinct marker weights [of (47)](guards.md). For a position $h$ and data group $i$ define

```math
     D_{hi}=\tfrac14[S_h N_i],\qquad W_{hi}=[S_h(N_i-1)],\qquad W_{h,A}=\sum_i(2\mathbf1_A(i)-1)W_{hi}.
```

Use $`D_{hi}`$ as a direction in the output space, and the $W$ as prices. Every $`W_{hi}`$ vanishes on $`\mathcal B_0`$. The four cross entries give $`W_{hi}\cdot D_{gj}=\mathbf1_{h=g,\ i=j}`$. Each $`D_{hi}`$ is orthogonal to every logical contrast, the marker, the primary prices and the comparison translates in the theorem. For the latter, the two labels of $h$ still have identical prices to each data label. For the marker, every term with signed group $h$ uses the reference as the other group.

Use one product of intervals

```math
      Q=\left\{\sum_{h,i}\theta_{hi}D_{hi}:0\le\theta_{hi}\le1\right\}.
```

Every child (42) for position $h$ uses $`W_A=W_{h,A}`$ and $`K=K_s`$ from [equation (54)](blocks.md). It exposes exactly $`\theta_h=\mathbf1_A`$ on $Q$, leaving every other position free. The loss on this summand is $`\delta K_s d_A(\theta_h)`$. This uses actual price evaluations on the sum. No auxiliary role flag is supplied as information to a price after a column has been chosen.

## 3. One core and two ordinary branches

Use (45) with the ordinary domain $`K_0`$ consisting of a point in $`\mathcal B_0`$, the switch cube, the six reports per potential selector and position with the bounds and constraints (53), and unit bounds on the logical bits and products. Its output $y$ is the physical point plus the switch contribution. The $pN$ affine maps read the same underlying logical entries (17) at every use, including when a product changes roles. Put the [identical blocks](blocks.md) on these maps to define $K$. The binary realizations from (51)–(53) give

```math
     \{\text{paired binary points}\}+Q\ \subseteq y(K) \ \subseteq y(K_0)\ \subseteq\mathcal B_0+Q .
```

Use [the transport construction (49)](guards.md) with $`B=\mathcal B+Q`$ and $`B_-=\mathcal B_-+Q`$. The guard hull is $Z$, and the full addition is $H=Q+Z$. By convexity the resulting $P$ contains $`C_n+H`$, since $`\mathcal B_-`$ covers all nonpaired words. This also covers arbitrary components of $H$, including fractional switches and every point of the guard hull. The interval and simplex descriptions of $H$ use $2pN+O(n)$ inequalities.

Every primary and comparison price is constant zero on the switch and guard summands. Thus its support on $P$ is the true support by (56). Its good coefficient functions are zero because its singles are all equal and no permutation can yield a selected price in (47).

## 4. Supports at the children

Take any base in the small primary box. The second set of inequalities on $`\mathcal B`$ bounds $`|[S_i(1-N_{\nu(i)})]|`$ by $`A_{I_{\nu(i)}}`$, subtracting the two half-centered products. Thus $`|L|\le M(M+1)\sum_i A_{I_i}/2`$. For $`0\lt\epsilon\le1/(4M(M+1))`$, (56) shows that $`q(p^0)+\epsilon L`$ retains precisely $`\mathcal B_0`$ in $`\mathcal B`$ and all paired words on the binary side. The cut $`\mathcal B_-`$ loses at least $3/8$. Take $`0\lt\delta\le c_n\epsilon`$ with $`c_n`$ sufficiently small, uniformly over all bases and the finitely many split and order choices. In (47) we have $`\lambda=\epsilon`$ because the switch prices have no reference singles and the logical losses use only contrasts. Every nonzero alternative defining $d$ is strictly negative, with upper bound $`-c\epsilon/2`$, by shrinking $`\delta`$ for the switch terms. Each child is selected and exposes only zero on $Z$.

The support of the ordinary branch $B$ exceeds the true support of $`C_n+Q`$ by less than $`c\epsilon/2`$ for small enough $`\delta`$, because the linear perturbations have bounded ranges on the fixed polytopes and the two supports agree at $`\delta=0`$. Shrink $`c_n`$ once to ensure this. Thus $`B+\mathrm{conv}\mathcal G`$ strictly loses, uniformly for every guard scale $`R\ge1`$. Also $`B_-`$ still strictly loses. On $y(K)$ the slack to the true support is exactly $`\delta(F+K_s d_A(\theta_h))`$, because the primary and marker values are fixed, switch motion leaves all logical contrasts unchanged, and the binary loss has minimum zero. The payment (54) is nonnegative. A genuine winning word with the right switch realizes equality. This proves the announced support equality. It also proves equality on positive combinations whenever a true point wins each term, by taking that point for the lower bound and adding the individual bounds for the upper bound.

## 5. Prices, columns and rank

Use the prescribed selected payments of [the transport lemma](guards.md#3-negative-and-positive-displays). Position $h$ pays by (54) scaled by $`\delta`$, other positions use zero. The required bound on the transported affine functions holds on every $`R_j(K_0)`$ at these selected prices by compactness and the finite list of unscaled payments, since $`\delta/\lambda=\delta/\epsilon\le c_n`$ and those formulas do not use the guard scale. Increase $A$ in (46) accordingly before fixing the large scale. The price determines $`\epsilon`$ by its reference singles, and $`\delta`$, position and split by its readings against the $`D_{hi}`$. Every base price is constant on paired words. For a given position and split the mixed test uses the counter, the two bare tests have different count penalties, and changing an order changes a cross coefficient. Equivalently, evaluate on paired words with free counters, then on a singleton with a one-bit payload. Thus there is no conflicting prescription at the same price. Section 2 of the transport lemma excludes conflicts on a price orbit.

On the core the same ordinary row (53) can be used across all splits and orders of the same test and position. The other branches strictly lose and each can use all of its ordinary slots positively by the zero-face observation in the transport lemma. Hence **one exceptional support covers all these profiles and role assignments**. There are $O(D+pN)$ ordinary inequalities, and the block lift costs $`O(N\log N)`$. Substitution into (50) gives (55). This is an exact real size argument for a tractable display built from boxes, linear inequalities, sorting lifts and convex hulls. It gives no time or bit bound for selecting arbitrary dual multipliers.

In particular for any list of distinct positions take the one switch point with all requested values and zero guard displacement. It wins on every named price. Fix one representation for each visible sum even if two decompositions of it were chosen in forming the panels. The payment equalities hold for that one representation on every row. For instance the same active word can have one selector in the first split and two in the second. Use the two counters at the two actual payload sizes. Orders placing the selected payload first in each active row expose that very same word and translate on both mixed prices.

For one position and one split, take the list of primary comparisons and all mixed children there. On any reference panel the exceptional values are determined for **every nonnegative column assignment**. They pay the whole slack on the primary comparisons and zero on the children by equal supports and tightness. This also kills all signed transfers (22) on that list. If an exceptional change is price-linear there, it must agree with the full change on every tested contrast, by the four-row price identity. At the reference child both vanish. All child differences are sums of tested contrasts, so the full change vanishes on every child. Conversely if the full change vanishes on every child then the exceptional change is exactly that linear function on the list. Thus the nonlinear rank equals the rank of the full array of jumps. By (43) it is **exactly $t(m-1)$ for every representative**, since the independent orders span each zero-sum rank space by adjacent swaps. With all reference orders identical and $`t\ge3`$ this also holds on double chains alone. Enlarging the list to other splits retains the lower bound. Even transfers from other optimizing panels of the same exceptional support preserve these zeros.

This argument uses only the visible price table and column sums. In particular the construction passes a test allowed to use all binary words, all points of $H$, every shared maximizing translate just specified, both cardinalities on one face, the four price comparisons, and the simultaneous positivity constraints of an all-price system on the containing display. It does not pass a requirement that every possible maximizing point of the display be a true sum.

## 6. An extra winner and a missing price

Suppose $`p\ge3`$. Choose three spare groups. Take a genuine mixed child winner, keeping its sign products among all nonspare groups. Prescribe contrasts $`v_{ij}=-1`$ among the three chosen groups, and zero between them and the other groups. For any remaining spares use zero on all their incident edges. Use singles $1/2$, internal products zero, and cross entries $`(1+\sigma\tau v_{ij})/4`$ at endpoints of signs $`\sigma,\tau\in\{1,-1\}`$ within groups.

These moments lie in $`\mathcal B_0`$. Restricted to any two original groups they are a distribution of paired words, choosing unbiased signs with correlation $`v_{ij}`$. Each constraint of $`\mathcal B`$ involves at most two original groups. The logical readings stay in their unit boxes, and all data and counter inputs are unchanged. Only those inputs enter (51)–(53). The point therefore has a core lift and, with the right switch, attains the same winning score.

On every binary word, paired or otherwise, the sum of the three contrasts is at least $-1$. Indeed the three signs lie in $`\{-1,0,1\}`$, and with no zeros either all agree or exactly one differs. Every direction of $H$ annihilates all contrasts. Thus the new point with sum $-3$ cannot belong to $`C_n+H`$. The negative sum of those three prices has support at least three on $P$ and exactly one on the true sum. [Exact checks](display.py) include a six-group example, the primary support inequalities and the switch pairings. The three-label inequality is classical. Adding it would reject this witness, with no conclusion about all other missing prices.
