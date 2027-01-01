# Sharp cost for covering the integer grid by capped moment tests

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author obstruction within the [planar construction](plane.md). This tests improvements by changing the intervals, caps or sparse square bases. It does **not** require the [abstract capped hit implication](hit.md) for arbitrary linear forms. A failure of soundness here supplies an actual nonnegative integer pair array that fits the prescribed fields, violates a word and passes the local budgets at **zero** allowance.

The count adapts [SWITCH's interval argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/families.md) at `0194cabe63cb3be8bbdc5433afaab9014bcc70cc`. [PRICE's sparse square test](../tp-price-flags/intervals.md#sparse-mask-lists) at `185c06abbd45f916ba69cbe8c163d3361d07a739` already uses random restriction and separation for the stronger abstract implication on a face, allowing the list to depend on the row. Here we must realize a separating functional **through the actual grid input**, respecting size, nonnegativity, the prescribed readings, scalar budgets and moment box. We use complementary label pairs and a compensating mask. This concerns local soundness on the entire grid for each allowed test, distinct from a global polytope lower bound.

## Rules and statement

Use the notation and scaling of [the upper bound](plane.md). One test fixes disjoint $`U,D\subseteq[k]`$, integer cap $`1\le s\le k`$, and any list of ordinary multilinear monomials. Take the variables on all labels with $`z=\sum_i X_i`$, or just those in $D$ with the corresponding sum. Use any square bases in the span of this list, even dense combinations with arbitrary real coefficients. Test $`L(q^2)\ge0`$ and $`L((s-z)q^2)\ge0`$ for the chosen bases. Require $`L(1)\ge0`$, $`L(X_i)\ge0`$, $`L(z)\le sL(1)`$, the moment box $`[-2,2]`$ and the mass, singleton and pair budgets from the upper bound at allowance $`\tau`$. These scalar tests include the consequences of the constant and degree-one square tests needed below. A linear form may be extended by assigning arbitrary values to untested moments inside the box.

On nonnegative integer grid inputs impose the following conditions on a test.

* It accepts if the stated system is feasible at $`\tau=0`$.
* Acceptance on a required input needs feasibility at $`0\le\tau\le3\epsilon`$.
* Whenever it accepts, $`F_{U\cup W}\ge0`$ for every $`W\subseteq D`$.

No guarantee on abstract moment forms lacking such input budgets is imposed. Tests can be selected freely at each required input, provided each selected test has the above properties on the grid. Demand coverage of all selected label sets by the accepted intervals $`[U,U\cup D]`$ there. Count the maximum of the number of intervals used at one input and the largest number of distinct monomials in one list, after expansion in ordinary squarefree monomials.

**Claim.** This count is at least $`\exp(\Omega(r^{1/3}\log r))`$. The [upper proof](plane.md) has matching order for this count. Its unrolled tree supplies a cover by the accepting leaves, and all listed monomials per leaf have degree $`O(r^{1/3})`$. The lower bound also covers stand-alone local tests with only exact feasibility, by taking the allowance to be zero. It charges explicit lists and intervals. It gives no such charge on general Boolean gates, arbitrary dense subspaces counted only by dimension or real lift inequalities.

## One required input forces a large optional set

Take $`l=\lfloor r^{2/3}\rfloor`$, a fixed core of $`r-l`$ labels and $`q=2r+l`$ outsiders $E$. Sum the pair arrays of the core joined to each $l$-subset of $E$ with unit weights. These integer coordinates are at most $`Z=\binom ql\le2^q`$, so they fit. For estimates divide the normalized grid readings by $`Z/M`$ to use the uniform law. The raised allowance is at most $`3/(8R(k+1)^2 Z)`$, which times $`2k`$ is less than $`1/8`$. Write $`\widehat F,\widehat a`$ for the rescaled readings. Every successful test therefore gives

```math
 \sum_{i\in D'}\widehat a_i\le s\widehat F_U+1/8
                     \qquad(D'\subseteq D).                         \qquad (1)
```

Indeed sum the selected lower bounds on singleton moments, use nonnegativity elsewhere and then the cap and the mass budget.

Test the uniform layer of $`m=\lfloor r^{1/3}\log r\rfloor`$-subsets of $E$. Every relevant interval has $`U\subseteq E`$. Unless the interval count already suffices for the lower bound, some accepted interval satisfies

```math
                 |U|\le r^{1/3}/16,\qquad |D\cap E|\ge 7q/8 .           \qquad (2)
```

Indeed larger mandatory sets have covered fraction at most $`(m/q)^{r^{1/3}/16}`$, and with small mandatory sets and fewer optional outsiders the fraction is at most $`(15/16)^m`$ for large $r$. Both estimates follow by sampling without replacement.

The number $j$ of hits on $U$ has mean $`|U|l/q\le1/16`$ and second factorial moment at most $`(|U|l/q)^2`$. Thus $`\widehat F_U\le 1+1/512`$. On $`D\cap E`$ the singleton sum before subtracting cross pairs is at least $`7l/8`$, and the cross pairs cost at most $`l\mathbb E j`$. Hence (1) implies $`s\ge l/2`$ for large $r$.

Put $`b=k-|U|-|D|`$. If $`|U|\le1`$ then $`\widehat F_U`$ is just the miss probability, at least $`15/16`$. Each miss contributes at least $`r-b`$ optional incidences, and a single hit contributes zero demand. By (1) and integrality,

```math
                        |U|\le1\quad\Longrightarrow\quad r-b\le s . \qquad (3)
```

## A dyadic separating form

For $`a=\min(s,\lfloor r/4\rfloor)`$, choose $`t=\lfloor c\sqrt a\rfloor\ge2`$ with a sufficiently small absolute $`c\gt0`$. On $a$ Boolean variables $`B_i`$, let $`G=g(\sum_i B_i)`$. By [Lee, Prakash, de Wolf and Yuen, Theorem 1.1(1)](https://arxiv.org/pdf/1601.02311#page=3) with first root one and error $`1/100`$, no sum of squares of base degree at most $t$ approximates $`2G`$ within that uniform error. Here and below $r$ is sufficiently large.

Separate the closed ball of uniform radius $`1/200`$ about $`2G`$ from the closure of that cone of functions on the finite cube. The closure still misses the ball by the strict difference of radii. There is a functional of dual norm one nonnegative on the cone and taking $`2G`$ to at most $`-1/200`$. Its value at one is at most one and strictly positive. Indeed if zero, Cauchy–Schwarz for its moment matrix kills the linear and pair terms as $`t\ge2`$. Normalize to value one. Then the functional takes $G$ to at most $`-1/400`$.

Mix in the uniform cube expectation at weight $`\alpha=1/(4096a^2)`$. Since $`0\le G\le a^2`$, its value stays below $`-1/600`$. The moment matrix through base degree $t$ now dominates $`\alpha 2^{-3a}I`$ by the same inclusion inverse as in the [interior ball](plane.md#bit-cost-at-the-vertices). Indeed just keep the evaluation rows of size at most $t$, now weighted by $`2^{-a}`$. Round each reduced moment through degree $`2t`$ to the nearest multiple of $`1/H`$, $`H=2^{10a+32}`$, keeping the constant one. The matrix perturbation norm is at most $`2^a/H`$ and the change in $G$ at most $`(1+a+\binom a2)/H`$. Thus we obtain a dyadic form $P$ with

```math
 P(1)=1,\qquad P(Q^2)\ge0\quad(\deg Q\le t),\qquad P(G)\lt0 .          \qquad (4)
```

Every reduced monomial through degree $`2t`$ has value of magnitude at most one by splitting into two factors of degree at most $t$ and applying Cauchy–Schwarz. Each factor is idempotent and its complement has nonnegative square expectation too. Set all higher moments to zero.

## A forbidden grid point for every small surviving list

Fix the interval from (2). Set $`e=\max(0,r-b-a)`$ when $`|U|\le1`$, and $`e=0`$ otherwise. By (3), $`a+e\le s`$. Choose $`2a+e`$ distinct labels in $D$. Designate $a$ ordered pairs of these labels and set their active indicators to $`(B_i,1-B_i)`$. Set the remaining $e$ indicators to one. The restriction for the **tested moment form** sends all other indicators to zero, including those outside $D$. Thus the total count is the constant $`a+e`$.

Suppose all list monomials supported in the chosen labels have degree at most $t$. Then every tested square restricts to a square of base degree at most $t$, and the cap multiplier is constant nonnegative. Use $P$ after this substitution, scaled by $`H/M`$, as $L$. Every substituted monomial expands to at most $`2^a`$ signed terms after reduction, or vanishes if both members of a pair occur. Thus the moment box is satisfied even at untested indices, and singleton moments are nonnegative.

We construct the **input** using a separate completed selection on the same $a$ bits.

* For $`|U|\le1`$, complete the active labels to size $r$ by adding $`r-a-e`$ fixed labels outside $`U\cup D`$. There is room by definition of $e$.
* For $`|U|\ge2`$, take $`r-a`$ fixed fillers in $D$ outside the paired labels. There is room by (2). Also take one genuine $r$-mask containing all these fillers, exactly two labels from $U$ and no paired label. This needs $`a-2`$ additional labels outside $U$ and the paired labels, available again by (2).

Let $`C_i`$ be the completed indicators in the relevant case, so $`\sum_i C_i=r`$ identically and they vanish on $U$. Use entries $`H P(C_i C_j)`$, adding $H$ times the genuine mask pair indicator in the second case. Each is an integer between zero and $`2H`$, since $`C_iC_j`$ and its complement are idempotent of degree at most two. These fit the actual fields. Summing incident pairs reads the singleton $`P(C_i)`$ and summing all pairs reads unit mass before the factor $`H/M`$ and any additional genuine mask. Both follow identically from the constant total.

For the completed selection the mass loss on $U$ is one and the singleton demands are its singletons in the same units. For the additional mask the loss on $U$ is zero, and it contributes **minus one** to each filler demand because it has exactly two hits. All its changes to demands are nonpositive. Consequently $L$ meets every singleton lower bound on $D$ and has exactly the allowed total. Pair upper bounds hold since the paired and retained constant labels use the completed moments, other tested pairs have zero moment, and any added mask only increases capacity. Hence the test accepts at zero allowance.

Select $W$ consisting of the first member of each of the $a$ pairs. The loss on $`U\cup W`$ is $`(H/M)P(G)\lt0`$, since even there the added mask still has exactly two hits. This is an actual forbidden input. It contradicts the local soundness requirement.

## Counting the surviving monomials

Every $`(2a+e)`$-subset of $D$ must therefore contain the support of a listed monomial of degree greater than $t$. Under uniform choice a fixed such support survives with probability at most $`((2a+e)/|D|)^t`$. If $`s\le\lfloor r/4\rfloor`$, then $`a=s`$ and $`e=0`$ by (3) or definition. Otherwise $`2a+e\le r+a\le5r/4`$. Always $`|D|\ge7r/4`$. The union bound forces at least

```math
 \left(\frac{|D|}{2a+e}\right)^t
            \ge\exp\big(\Omega(r^{1/3}\log r)\big)
```

listed monomials. Indeed for $`a\le r^{5/6}`$ the log ratio is $`\Omega(\log r)`$ and $`a\ge l/2`$. Above that range the ratio is at least $`7/5`$ and $`\sqrt a\ge r^{5/12}`$. This proves the claim.

The same argument also applies if locally unsound tests are suppressed only on a fixed list of **negative pair coordinates**, since the counterexample has no negative pair. Additional input-dependent restrictions that can reject our feasible witness, or global cancellations among erroneous local tests, need separate arguments. Neither the cover count nor the monomial count is compulsory in an unrestricted planar formulation.
