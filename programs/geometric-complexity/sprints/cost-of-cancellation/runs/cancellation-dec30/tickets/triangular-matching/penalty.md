# How much negative contribution must one matching carry?

**Candidate.** Fix exponents $a,c\gt0$. For all sufficiently large even $N$ and any single exact homogeneous signed graph computing complete perfect matching support with $`G\le N^a`$ comparisons, all but a fraction less than $`N^{-c}`$ of perfect matchings have the property below. Constants may depend on $a,c$. The graph comes first and the exceptional set can depend on it.

For each preactivation $`z_i`$ let $`L_{ie}`$ be the maximum absolute coefficient of edge $e$ among its actual linear pieces. Use any one [resolution (2)](faces.md#resolutions-and-a-signed-identity) representing that matching $M$. Then

```math
\sum_{i=1}^G(-\lambda_i)_+ \sum_{e\in M} L_{ie}=\Omega(N)
\qquad\text{or}\qquad
\sum_{i=1}^G(-\lambda_i)_+ \sum_{e\notin M} L_{ie}=\Omega(N^2). \qquad (8)
```

Here the disjunction means at least one of two **fixed** thresholds. Every resolution on every open comparison cell for $M$ is included. The proof gives a version even for unrelated lift points giving the correct difference. A rescaling of an individual hinge by a positive factor with inverse rescaling of its outgoing weights leaves (8) unchanged. The sums measure price sensitivity. They charge no additional gate for changing one coordinate or for sharing a value.

## A strengthened version

Test odd subsets $U$ of the $N$ labels with $`3\le|U|\le k`$, for a sufficiently large constant $k=k(a,c)$. Use the price $`u_U=\mathbf1_{E(U)}`$ on internal edges. The support is $`(|U|-1)/2`$, attained by pairing all but one label of $U$ inside and completing across the complement. The entire slack matrix is

```math
S_{UM}=(|U|-1)/2-|E(U)\cap M|. \qquad (9)
```

Allow **any** $d$ with $`v_0+\sum_i d_i v_i=M`$. Use (3) from [the projected slack calculation](faces.md). Index the $2G$ legs by $j$, giving a nonnegative row function $`f_j(U)`$ equal to the positive or negative part of a preactivation, and matching coefficients $`y_j(M)`$ equal respectively to $`\lambda_i-d_i`$ or $`d_i`$. Fix for each leg any common nonnegative edge cover

```math
0\le f_j(U)\le \sum_{e\in E(U)} l_{je}\qquad\text{for every tested }U.
```

For example use $`l_{je}=L_{ie}`$ for either leg. Every piece is linear, including on its closure. One may instead take the maximum positive part of the corresponding signed coefficient. Set

```math
C_e(M)=\sum_j (-y_j(M))_+ l_{je}.
```

For the chosen covers there is a constant $`\theta\gt0`$ such that, with the same exception bound, **every** representing $d$ satisfies

```math
\frac{\sum_{e\in M} C_e(M)}{N/2}\gt\frac{\theta}{4}
\qquad\text{or}\qquad
\frac{\sum_{e\notin M} C_e(M)}{D-N/2}\gt\frac{\theta}{4},\qquad D=\binom N2. \qquad (10)
```

For $`d_i=s_i\lambda_i`$ with $`0\le s_i\le1`$ the two negative parts sum to $`(-\lambda_i)_+`$, giving (8). For unpaired choices of lift points there can be a negative difference at one endpoint even if the width change is nonnegative. Only the two-leg conclusion (10) is then asserted. Convex combinations giving $M$ are valid because the identity is affine in $d$. At an exceptional tie where a formal choice gives a point outside the target, that choice is **not** a matching witness.

## Why the shift is hard

We need just the following consequence of [Sinha, v1, Theorem 1.2](https://arxiv.org/pdf/1711.10145v1#page=3) ([SODA](https://doi.org/10.1137/1.9781611975031.104)). For every constant $p$ one can choose $`0\lt\epsilon\lt1`$ and $`k=\lceil 1+1/\epsilon\rceil`$, independent of $N$, so that

```math
\mathrm{rank}_+(S+\epsilon\mathbf 1)\gt N^p. \qquad (11)
```

To see this, put $n=N/2$. Restrict to rows on the first $n$ labels. Every ordinary matching there extends to a perfect matching on all $N$ by pairing unused originals with their copies and duplicating the matched edges on the remaining copies. Select one column per ordinary matching. From a nonnegative factorization of this restriction with $r$ terms use one nonnegative variable per term and equate its row products to the shifted slacks. Impose nonnegativity and degree at most one on the original edges. The projected polytope contains all ordinary matchings. For a tested set its allowance is at most $`(1+\epsilon)(|U|-1)/2`$ since $`|U|\ge3`$. For larger odd sets the degree bound $`|U|/2`$ suffices. Singletons impose nothing extra. By the [Edmonds description recalled on page 2](https://arxiv.org/pdf/1711.10145v1#page=2), the projection lies in the $`(1+\epsilon)`$ dilation of the ordinary matching polytope. Thus $`r+O(n^2)`$ inequalities would give that approximation. Theorem 1.2 bounds this number below by $`\binom n{\alpha/\epsilon}`$ with an absolute $`\alpha\gt0`$ for $`2/n\le\epsilon\le1`$. Choose $`\alpha/\epsilon`$ an integer greater than $p+3$. This proves (11). The argument uses the printed approximation theorem as an external premise and does not need a row-count convention in its proof of Theorem 3.3.

## From a cheap set of columns to a forbidden factorization

Take $p$ greater than $a+c+6$ in (11) and set $`\theta=\epsilon/\binom k2`$. Suppose a set $\mathcal A$ of density $`\delta\ge N^{-c}`$ admits witnesses violating (10). Fix one per matching for every row. Complement each negative leg against its cover. On these columns,

```math
S_{UM}+\sum_{e\in E(U)} C_e(M)
=\sum_j (y_j(M))_+ f_j(U)+\sum_j(-y_j(M))_+\left(\sum_{e\in E(U)}l_{je}-f_j(U)\right). \qquad (12)
```

This is a nonnegative factorization with at most $4G$ terms. Simply discarding negative terms would leave an uncontrolled error in each entry.

Choose $`T=\lceil N^{c+4}\rceil`$ independent uniform permutations of the labels. For column $M$ keep just the permutations $\pi$ with $`\pi M\in\mathcal A`$, averaging (12) at $`(\pi U,\pi M)`$ over those hits. The hit count is column-dependent and independent of the row. For each permutation one can zero the column factors at misses and divide them at hits by that column's total hit count. Concatenating gives at most $4GT$ nonnegative factors. Slack is invariant under simultaneous relabeling. The new penalties $`\overline C_e(M)`$ are the hit averages of $`C_{\pi e}(\pi M)`$.

There exists a list for which every column is hit and every new penalty is at most $`\theta`$.

* For a fixed column, the chance of fewer than $`T\delta/2`$ hits is at most $`\exp(-(1/2-\exp(-1))T\delta)`$, by Markov applied to the exponential of minus the hit count.
* Conditional on the hit locations, the successful permutations are independent uniform hits. Given a particular image matching, a matched edge maps uniformly over its matched edges and an unmatched edge uniformly over the others. This follows by permuting matched pairs and swapping their endpoints. For a fixed $M,e$ each observation $`Y=C_{\pi e}(\pi M)/\theta`$ is in $`[0,N^2]`$ and has mean at most $1/4$ by the failed bounds in (10). Convexity on that interval gives $`\mathbb E\exp(Y/N^2)\le1+(\exp(1)-1)/(4N^2)\le\exp(1/(2N^2))`$. On $r$ hits the chance of mean greater than one is at most $`\exp(-r/(2N^2))`$.
* On the first event's complement $`r\ge N^4/2`$. The two error bounds permit a union over fewer than $`(D+1)N^N`$ tests for all large $N$.

Finally add one nonnegative factor per edge with row $`\mathbf1_{e\in E(U)}`$ and column $`\theta-\overline C_e(M)`$, then one more with row $`\epsilon-\theta\binom{|U|}2`$ and constant column one. We obtain exactly the matrix in (11), with at most $`4GT+D+1\lt N^p`$ terms. This contradiction proves (10). Averaging over **all** permutations without a bound on the number retained would lose the rank comparison.

## What this forces and what it misses

For an actual crossing test take the alternative common cover $`l_{je}=\max_{U:\,e\in E(U)} f_j(U)/\binom{|U|}2`$ with empty maximum zero. For any tested row the sum over its edges dominates that row. A positive term on a negative leg now requires a tested row strictly on the opposing side of the selected endpoint. A persistent tie at the matching price may have allowed that endpoint. There need not be two strict signs. At such a row there must also be a positive contribution in (3), since true slack is nonnegative. This tests actual interaction of suffix choices with row prices. The bound allows different rows for different terms.

Polynomially many preselected covers or graphs can be tested simultaneously by increasing $c$ before the union bound. The existential choice of the graph may still precede all prices. Nothing sums (8) over a set of prices as if those were distinct comparisons. Nor does (8) force the second alternative in isolation. In a bare signed factorization (9) has one nonnegative row term and a subtraction of the internal indicator for each matched edge. This spends one unit on each matched edge and zero on every unmatched edge. Such an array lacks the triangular recursion. A proof forcing the second alternative alone would have to use more structure than (12).

## Verification

[Penalty.lean](Penalty.lean) proves (12), nonnegativity of the corrected row factors and the exact residual calculation assuming the cover and final bounds. Both printed declarations use `propext`, `Classical.choice` and `Quot.sound` at trust zero. Use [the Lean command](ancestors.md#limits) with `Penalty.lean`. [penalty.py](penalty.py) checks the averaging and residual identities exactly on 390 entries for $`K_6`$, using different hit counts of 432 and 433. Run `python3 -B penalty.py` here. The example supplies a deliberately expensive nonnegative decomposition plus signed cancellations. Neither test proves the asymptotic concentration, factor counts, nor the external lower bound.
