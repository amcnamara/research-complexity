# Which original rows can actually be dropped?

**TRANSFER · obstruction to a common deletion argument.** We use the supervisor's suggested quotient and dual test. After the primary restriction, fix the affine hull of the entire optimizing preimage, keep all its equations for free and project to the retained display. Call it *literal deletion* to drop some of the remaining inequalities and keep this affine hull and this map. The result here allows any dual witnesses, changing at every price. It concerns literal deletion. A new formulation of the child may be much cheaper.

## Kernel accounting

On any common span $E$ of changes, let $A$ give displayed differences and $P$ forget the extra coordinates. Restrict $A$ to $`E\cap\ker(PA)`$. Its kernel is $`E\cap\ker A`$ and it maps onto $`A(E)\cap\ker P`$ by definition. Consequently

```math
 \dim(E\cap\ker(PA))-\dim(E\cap\ker A)\space
       =\dim(A(E)\cap\ker P).
```

Even after pooling incidences this is at most one for a single register product, and at most $`r(2d+r+1)/2`$ for forgetting the entire register, by subtracting the two display dimensions. In [the pyramid construction](motion.md) it is zero since the last coordinate is affine in a retained bit there. The high-dimensional joint kernel in that proof is already present in the child. This argument applies also to any collection of signed coefficient differences with a common linear display map. It gives no rule deleting physical gates.

## The common set condition

On the fixed affine hull $U$ write $`s_i(x)\ge0`$ for the remaining original rows, $`\pi`$ for the affine projection and $D$ for the resulting polytope. Its affine hull is $`\pi(U)`$ by the definition of $U$. Write $`\ell_F(y)\ge0`$ for one affine inequality of each relative facet of $D$. A subset $I$ of rows is sufficient exactly when for each facet one can write

```math
       \ell_F(\pi(x))=\sum_{i\in I}\mu_{Fi}s_i(x)\quad(x\in U),\space
       \qquad \mu_{Fi}\ge0 .                                  \qquad (14)
```

Sufficiency follows by intersection of the relative facet halfspaces. Conversely the reduced system is feasible, and each facet slack attains minimum zero on it by the assumed projection. Linear programming duality in affine coordinates on $U$ gives (14), with no constant loss since the optimum is zero. Unbounded fibers are allowed. When the display is a point the empty list suffices. Thus the minimum sufficient size equals the minimum **union** of supports of one certificate per facet. One cannot choose a different retained list for every price.

Two elementary examples distinguish the quantifiers.

* Write $`0\le t_i\le1`$ for $j$ independent variables and project their average to a segment. At every linear price at most $j$ of the $2j$ rows suffice to certify the optimum. But the two nonzero signs force opposite halves, and every row is essential to the common list. This example can be added as a common summand to both sides of a real test pair on a spare retained coordinate.
* Duplicate every row in this example. Every single row can now be avoided even at **all** prices by using its twin. There is no simultaneous deletion of the set of individually avoidable rows. The minimum common list has one from each pair of twins. Alternatively, in the first example each row is avoidable at *some* price while no row can be dropped globally.

## Making arbitrary rows necessary at every primary restriction

Fix **any** pair of printed lifts in the question. This may be a genuine physical pair $`R=C_m+Q`$, an arbitrary pair meeting [all simultaneous tests](slices.md), or even a pair with [only the stars guarantee](stars.md). Choose a retained singleton direction $e$ on a spare label, so every tested primary is zero on $e$. There is such a label for the given sizes. We can require protection for any chosen subset of original rows on each side. The subsets are fixed before the primary is chosen. Here is the transformation of one side with $N$ rows $`s_i\ge0`$ and chosen subset $J$.

1. Cap the sum $`\sum_{i\in J}s_i(x)`$ by $M$ with one additional row whose slack is $`s_0=M-\sum_{i\in J}s_i`$. Choose $M$ large enough that the image stays the same and the cap has slack witnesses at every primary. Take one lift of each displayed vertex. Also, for every exposed face and every original inequality capable of slack above it, take a witness with that slack. There are only finitely many faces and rows. A strict upper bound at these finitely many points works for every tested primary and preserves every original activity decision. If needed, include any prescribed finite list of incidence witnesses as well. A positive $M$ always suffices after increasing it.
2. Keep the unchosen rows. For each $`i\in J\cup\{0\}`$ replace its inequality by the free equation and two inequalities
   $`p_i+q_i=s_i(x)`$, $`p_i,q_i\ge0`$.
   Change the original display to
   $`\pi(x)+e\sum_i p_i/M`$, summing over the split rows.
3. The sum of the split slacks is $M$ at every capped point. Consequently every point gives exactly the full segment increment $`[0,1]e`$. For any fraction use $`p_i`$ equal to that fraction of $`s_i`$. The new display is exactly the old polytope plus this segment. It uses $`N+|J|+2`$ printed inequalities.

Use this on both sides, allowing different $J$ and $M$. Alternatively add the segment directly with two inequalities on a side where no protection is needed. The common summand preserves the physical identity when present. It also preserves every primary support difference and every secondary difference on whole maximizing faces because supports add and maximizing faces add. In particular this applies with **arbitrary** negative winners. Both split rows are active at a primary exactly when the original row was active. For an inactive row take a witness with positive slack and split it strictly. The two cap halves are never primary active. Thus the new primary active count is at most twice the old count.

Now restrict to **any** one primary on either side and forget the register. For every split index $i$ not tight throughout, its two variables may vary oppositely in the direction $`d_i`$ increasing $`p_i`$ by one and decreasing $`q_i`$ by one. Indeed at some optimizer the two are strictly positive and there is room for both signs. Thus $`d_i`$ belongs to the direction space of the fixed affine hull, *including every implicit equation*. It affects no other row. The retained projection of the direction is $`e/M`$.

Deleting just the lower bound on $`q_i`$ now allows the full positive ray, with unbounded retained image. Deleting the lower bound on $`p_i`$ does the same in the other direction. More precisely, evaluating the linear parts of (14) on this direction gives

```math
      \mu_{F,p_i}-\mu_{F,q_i}=\ell_F^{\rm lin}(e)/M.              \qquad (15)
```

Since the display contains a segment parallel to $e$ and is bounded, some relative facet slack has positive linear part on $e$ and another has negative linear part. Otherwise one sign of the line could continue forever by the facet inequalities. The same two facets therefore force opposite halves of **every** inactive split row in **all** choices of certificates. The singleton price itself need not expose a facet. This proves the claim even after changing which dual optimizers are used for different facets.

With $J$ all the rows on both sides, **no remaining row at all is literally deletable** after the primary active rows have been replaced by equations. The total printed count is at most $`2(N_++N_-)+4`$. With just the positive side protected it is $`2N_++N_-+4`$. For a positive lift alone with no cost assumed for the negative term the bound is $`2N_++2`$, adding the same segment to the mathematical negative summand. To protect only a specified set of changing original slacks, include that set in $J$. Each nonzero change forces a change of at least one of its two parts. If an original motion is in the primary face one can keep a fixed segment fraction along it.

## Budget and the point where the argument stops

* Apply this to [the shared star construction](stars.md). Even with one supplied child used for every center before splitting, across all its Boolean primaries and both signs, all surviving rows of the modified lift can be indispensable. The added segment does not cure the two-disjoint-edge failure. The charge is at most twice (10) plus four.
* Apply it instead to [the simultaneous reset](reset.md). Given a passing pair of total price $N$, the resulting pair passes the **entire** Boolean test at printed cost $`2N+O(u^{5/2}/\log u+u^2)`$, has combined primary active count $`O(u^2/\log u)`$ at every such price, and has no further literal deletion there on either side. The result holds at the very same cubic cap for inputs leaving that much room. In particular a subcubic family of passing pairs would give a subcubic family with this obstruction. No such existence assertion is needed or made.
* For physical pairs the split alone preserves physical exactness unconditionally, at the stated factor, with the original active counts at most doubled. The reset in general preserves only the tests. If the best physical cost is subcubic along a subsequence, the split alone fits the cap there for sufficiently large sizes. This refutes a universal claim of **additional literal deletions** on every such presentation in precisely the cheap case where one would want to use it. It says nothing about minimal presentations or about a lower bound attained through already active rows.

The example is reversible under redesign. Contract the split description back to the original lift plus a separately displayed segment. This may save many rows while preserving the whole displayed image. One could even cancel the common segment when only a new pair for the child is required. The proof of necessity above fixes the projection and its affine domain. It does not forbid adding new equations that cut the domain to a smaller set while still covering the image. An argument for an improved physical exponent needs control over the cost **after such redesign**, or a different source of loss.
