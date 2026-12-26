# Discarding extra true supports can already be expensive

This control concerns the **output of a proposed conversion**. Fix the paid redesign and allow a completely new positive bit $J$, independent of any supplied proof syntax. Require only $`A\lor J=f`$, hence truth on every missed positive. Count those inclusion-minimal supports of $J$ that contain **no** missed positive. They are avoidable for an unrestricted truth table, by taking the upward closure of the misses. Polynomial-size positive replacements can nevertheless require factorially many.

## One total example

Use an $`m\times m`$ board of independent bits. Let $D$ require a one in every row, $C$ test for two ones in some row or column, $B$ be the conjunction of the diagonal, and $W$ the OR of the off-diagonal. Use

```math
 G=C\lor B,\qquad H(z)=D(C\lor z),\qquad
 A=DC,\qquad f=H(\neg G)=DW.
```

Indeed if $D$ holds and $W$ fails the board is exactly the identity. With $D$ and $W$ true, either $B$ fails or there is a collision. All tests are positive except for the displayed single negation. A prefix OR and a running test for a second one on each line suffice for $C$. Thus both source and positive answer have size $`O(m^2)`$. A positive producer for $DW$ accepting all proofs has the same order of gates plus covers. The positives missed by $A$ are exactly the permutation matrices other than the identity. For these, the guard is low. The identity is false with $`D=1`$.

## A restriction for each exterior

Write $`\mathrm{PM}_k`$ for bipartite perfect matching on a board of side $k$. For $`2\le k\le m-2`$, any positive $J$ with $`A\lor J=f`$ satisfies the following alternative.

* $`S_0(J)\ge S_0(\mathrm{PM}_k)`$.
* $J$ has at least $`(m-k)!-1`$ distinct inclusion-minimal true supports **without any perfect matching**, each exactly a permutation outside the same principal block of side $k$, with no edges across the boundary.

Fix a nonidentity permutation on the last $`m-k`$ rows and columns. Put exactly those entries outside the first block and leave the first block free. On every block with a perfect matching the enlarged board contains a missed positive, so $J$ succeeds by monotonicity. If $J$ never succeeds without a block matching, this restriction gives a positive circuit for $`\mathrm{PM}_k`$ using no extra gates. Otherwise shrink a successful board without a matching to a minimal true support of $J$. It still has no matching. Since $`J\le f\le D`$, every exterior row must keep its sole entry. Thus one such support identifies its exterior permutation uniquely. Repeat for every nonidentity permutation. This counts distinct minimal supports even when unboundedly many may share one gate or one proof context.

Take $`k=\lceil(\log_2 m)^4\rceil`$ at large $m$. By [Cavalar, Göös, Riazanov, Sofronova and Sokolov, v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1), $`S_0(\mathrm{PM}_k)\ge 2^{k^{1/3-o(1)}}`$. This exceeds every fixed polynomial in $m$. The second case therefore holds eventually for every polynomial-cost family. Its count has log at least $`(1-o(1))m\log_2 m`$ by the factorial estimate. This leading term is tight. Taking $`J=DW`$ uses at most $`m^m`$ minterms, since a successful board retains one label per row while keeping some off-diagonal label.

In particular a polynomial conversion requiring **only** minimal supports containing a miss would already fail on this example. So would any conversion imposing a polynomial cap on the other minimal supports, even if the language could be replaced freely for this redesign. Allowing arbitrary additional supports makes $`J=f`$ available. A new positive redesign can also take $`A=f`$.

**Comparison.** [BAND's lower witness](https://github.com/amcnamara/research-complexity/blob/dbec3a45a16b7f6eee1ff9d431ff248f1054b595/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/witness.md) also uses matching to obstruct the exact existence of a low witness. That result charges a common construction across branch parameters on a band and uses sparse hosts for the exponent. Here every edge is an ordinary raw input of a single total function, the replacement can be chosen separately at each length, and we count the necessary deviations from exact closure using the dense theorem. [Finite checks](minima.py) test all boards through side four and all allowed positive truth tables on a two-by-two block with a nonidentity exterior of side four.
