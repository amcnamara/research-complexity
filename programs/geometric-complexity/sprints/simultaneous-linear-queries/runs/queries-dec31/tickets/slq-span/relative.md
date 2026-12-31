# Large overlap persists at a fixed relative allowance

**SPAN · strengthening of [the forced-color construction](forced.md).** Can choosing slightly longer lists remove the obstruction? For a fixed small positive **percentage** the answer is still no. The forced graph can occupy a constant fraction of the whole budget. This statement concerns all list choices in one supplied dictionary, including a transformation of any prospective counterexample to the remaining query bounds.

## Claim

Write $`u=8v`$, $`\ell=\lceil\log_2 u\rceil`$. From any full scheme at size $v$ of worst cost $`t(v)=o(v^2)`$ construct one at size $u$ with at most $`u^3`$ measurements and worst cost

```math
                 O(t(v)+u\ell^6)=O(n),\qquad\space
                 n=2\left\lceil(t(v)+u\ell^6)/2\right\rceil .       \qquad (16)
```

Its mean shortest cost $M$ on the full grid is $`\Theta(n)`$. There is an absolute $`\eta\gt0`$ such that for **any** policy of successful lists of mean length at most $`(1+\eta)M`$, every test by individually containing spaces as in [the statement of (12)](forced.md#statement) with $`s=o(u^2)`$ and $`H=o(nu/\ell)`$ has

```math
                              O\ge 12 n.                           \qquad (17)
```

Here $O$ on the left is the expected ordered overlap from [equation (4)](overlap.md#statement). In particular $`H=O(u^2\log u)`$ qualifies. For singleton readings a uniform bound $`p_{ij}\le\beta p_i p_j`$ requires $`\beta=\Omega(u^2/n)`$ by (3). The obstruction applies to every grouping with low enough cost, even when different groups are chosen at different queries.

The input may be [CONSTRUCT's subquadratic scheme](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md), also obtained by [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md). As in (11), either hypothetical $`o(v^{3/2})`$ or $`o(v^2/\log v)`$ access survives. Redesign remains a genuine escape. The special columns can still be replaced by their coordinates at cost $`O(n)`$.

## A constant number of carry anchors

For every $`\delta\gt0`$ there exists an integer $k$ independent of $u$ with the following property for all sufficiently large $u$. For independent uniforms $`a_1,\ldots,a_k`$ in $`\{0,\ldots,K-1\}`$, $`K=u^4`$, with probability at least $`1-\delta`$ the sums

```math
                    \sum_{j=1}^k e_j a_j,\qquad |e_j|\lt u,\space
                    \quad e_j\in\mathbb Z
```

include every integer in $`[-2K,2K]`$. Only existence will matter.

Use the nonnegative periodic function

```math
 F(\theta)=\left|\frac1u\sum_{j=0}^{u-1}\exp(2\pi\mathrm{i}j\theta)\right|^2,\space
 \qquad f(\theta)=\mathbb E_a F(a\theta)
```

on the unit circle, with $a$ one uniform integer. We first show

```math
 \int f^6\le C/(uK),\qquad\space
 \sup_{\|\theta\|\ge 1/(8K)} f(\theta)\le 7/8 ,                   \qquad (18)
```

where $`\|\cdot\|`$ is distance to the nearest integer.

For the integral, expanding the square and summing the geometric progressions in $a$ gives

```math
 f(\theta)\le 1/u+(2/u)\sum_{j=1}^{u-1}\space
                 \min(1,1/(2K\|j\theta\|))
```

with a zero distance contributing one. If $`f\ge\alpha\ge16/u`$ then at least $`u\alpha/4`$ indices have $`\|j\theta\|\le4/(K\alpha)`$. Otherwise the other terms, each at most $`\alpha/8`$, give a contradiction. Two such indices have distance $`d\le8/\alpha`$ by sorting. Thus for a rational $`b/d`$,

```math
                  |\theta-b/d|\le8/(dK\alpha).
```

For every good index $j$ the distance of $`jb/d`$ to the nearest integer is at most $`4/(K\alpha)+8u/(dK\alpha)\lt1/d`$ for large $u$, so this is an integer. Also $`j|\theta-b/d|\lt1/2`$. Using the largest good index therefore gives $`|\theta-b/d|\le16/(Ku\alpha^2)`$. There are $`O(\alpha^{-2})`$ possible rationals on the circle. The level set has measure $`O(1/(Ku\alpha^4))`$. Integrating this bound against $`6\alpha^5`$ up to one, and using the trivial bound below $`16/u`$, proves the first part of (18).

For the second part choose $`1\le j\le K/2`$ with $`\|j\theta\|\ge1/32`$. Take one if possible, otherwise round $`1/(32\|\theta\|)`$ up. Among any pair of grid integers at distance $j$, one has $`\|a\theta\|\ge1/64`$. There are at least $`K/2`$ such pairs and each integer occurs at most twice. On at least a quarter of the grid $`F(a\theta)\le(32/u)^2\le1/2`$, proving (18).

Now choose $`e_j`$ independently as differences of two independent uniforms on $`\{0,\ldots,u-1\}`$. Conditional on the anchors, the probability of a particular integer sum $t$ is

```math
 \int_{-1/2}^{1/2}\cos(2\pi t\theta)\prod_{j=1}^k F(a_j\theta)\,d\theta .
```

This follows by expanding and integrating the integer frequencies. For $`|t|\le 2K`$ the integrand is nonnegative on $`|\theta|\le1/(8K)`$ and the integral there is at least $`c/(kuK)`$ with an absolute $`c\gt0`$. Indeed on $`|\theta|\le1/(100kuK)`$ each factor, including the cosine, is at least $`1-1/(10k^2)`$ by the cosine bound for the individual phases. For $`k\ge6`$ the expected integral of the product outside the larger interval is at most $`C(7/8)^{k-6}/(uK)`$ by (18) and independence. Take $k$ sufficiently large and apply Markov's inequality. With probability at least $`1-\delta`$ this one tail integral is smaller than $`c/(kuK)`$, giving strictly positive probabilities simultaneously for all the required $t$.

## Adjusting the columns

Use the [graph](graph.md#local-rank) with the new $n$ from (16). The same proof applies since $`u/n\to0`$. Take $`\delta=2^{-15}`$ in the carry estimate. Take a prime

```math
                \sqrt{u^3/n}/32\le q\le \sqrt{u^3/n}/8
```

by the same prime interval as in the first construction. In particular $`q/\sqrt u\to\infty`$, $`nq/u^2\to\infty`$ and $`m q^2\le u^3/4`$. Put $`b=2\lfloor u/8\rfloor`$, $`h=\lfloor b/(8\ell)\rfloor`$, $`f=\lfloor u/(8(k+16))\rfloor`$. The number of special columns is $`\lceil n/f\rceil=o(u)`$ and their total number of positions is $`O(n)`$.

In (13) use rows $`H_v`$ of $b$ signs with sum zero. Require independence modulo $q$ both on each set of at most $h$ vertices and within each batch of at most $f$ vertices. Sample rows independently and uniformly from the balanced signs. For a prescribed list of $r$ rows, at most $`2^{r-1}`$ sign vectors lie in the span of any prefix of length less than $r$, since $q$ is odd. There are at least $`2^b/(b+1)`$ balanced rows. Union bounds give failure probability at most

```math
       n^h h(b+1)2^{h-b}+\lceil n/f\rceil f(b+1)2^{f-b}=o(1).
```

Thus these rows exist. The separate batch requirement matters because $f$ can exceed $h$.

Use exactly the anchor, tag and completion arrangement of [the first construction](forced.md#graph-colors-and-column-coordinates), with $k$ carry anchors per vertex and choices $`|e_j|\lt u`$ at each. There is space since $`b+1+(15+k)f\le u`$. Allocate the entire pool of marked anchors separately from the carry anchors. Storage outside the graph and ordinary dictionary is $`O(k n u+n)=o(u^3)`$. The ordinary store costs at most $`u^3/4`$. On every query the color-zero fallback proves (16), with an absolute cost bound $`C_0 n`$ for some $`C_0`$. On the event that all raw coordinates are positive, any shortest list needs at least one index per chord by the [mask cancellation argument](forced.md#why-a-shortest-list-must-use-the-colors). Thus $`M=\Theta(n)`$.

## Counting exceptional vertices instead of rejecting a query

For the prescribed coloring put $`c_v=B_v/A_v\bmod q`$ when the denominator is nonzero modulo $q$, and formally replace that denominator by one otherwise. These colors still have the two distributional properties used in [the rank argument](graph.md#color-law-and-its-use-for-large-groups), conditionally on **every** value of the marked anchors. Multiplication by any nonzero scalar permutes the shifts. The joint residue domination is still at most two as $`q(b+1)/K=o(1)`$.

At any vertex the probability of a bad denominator is at most $`1/q+1/K`$. Also $`\mathbb E B_v^2=O(u K^2)`$ since the row has zero sum, so $`\Pr[|B_v|\gt q K]=o(1)`$. Outside these events $`t_v`$ in (13) is an integer of magnitude at most $`2K`$. The carry values miss the needed integer with probability at most $`\delta`$, by the simultaneous carry estimate. Thus the expected number $R$ of exceptions satisfies $`\mathbb E R\le(\delta+o(1))n`$. At an exception use one extra individual tag index to correct the residual. This does not change path cancellation. We still have a common list for all outputs.

On a positive query use the base count of one reading per edge, carry anchor and completion position plus the minimum ordinary cost. The shortest length is between the base and the base plus $R$. Given a list policy as in the claim, let $r$ be its excess above the query-wise minimum. Choose $`\eta\gt0`$ so that $`\eta C_0\le\delta`$, whence $`\mathbb E r\le\delta n`$. Discard queries having a raw zero or lists longer than $`D/8`$ with $`D=u^2`$. This costs $`o(n)`$ edges in expectation by the union bound and Markov's inequality. The mask independence proof holds on every remaining query since at most $`D/4`$ masks occur and the sum of the selected ordinary dimension, special dimension and target dimension is at most $`D/8+o(D)`$.

All but $`64(r+R)`$ edges therefore have the prescribed endpoint colors by the path and tag argument. A vertex with zero denominator might have no duplicated reading and no individual tag. Discard its incident edges separately, costing $`o(n)`$ in expectation. At least $`(16-128\delta-o(1))n`$ edges remain on average.

Now apply [the overlap proof](graph.md#color-law-and-its-use-for-large-groups). It requires $`H=o(nh)`$, $`s=o(D)`$, $`D/q=o(n)`$, $`h\le u`$ and $`n=o(D)`$, all valid here. The lower bound for the expected trace in (15) becomes $`((16-128\delta)/3-o(1))n`$. The final coefficient of $n$ is at least $`10(16-128\delta)/3-41-o(1)\gt12`$. This proves (17).

This strengthening uses the same two checks in [Mask.lean](Mask.lean). The moment bound, modified rank estimates, costs and claims about all near-minimum lists are hand proofs. No claim of priority or unrestricted lower rate is made.

## The extra budget at which this example stops working

There is also an escape **in the same dictionary** at mean excess at most $`(1+o(1))n`$. Use minimum ordinary lists. Always read exactly the fallback list for the special columns, including every individual tag. On positive queries the cost is the mandatory base count plus $n$. Shortest lists cost at least the base. On all other queries even the whole cost is $`O(n)`$ and their probability is $`o(1)`$. This proves the excess estimate.

Use one fixed label for this entire special list. It costs $`O(n)`$ in both $s$ and $H$. It contributes zero to the overlap for any balancing map satisfying (3), since its activation probability is one and the cap $`8s/d`$ tends to zero. One can for example use singleton labels on the ordinary readings, giving $`s=O(n)`$ and $`H=O(n\log u)`$. Hence after a larger allowance of the same asymptotic order **only the ordinary part** can still obstruct (4). This does not bound its overlap. The gap between compulsory and removable overlap in this example concerns the coefficient of the additional cost, even though the contribution in (17) can exceed the necessary scale by an unbounded factor.
