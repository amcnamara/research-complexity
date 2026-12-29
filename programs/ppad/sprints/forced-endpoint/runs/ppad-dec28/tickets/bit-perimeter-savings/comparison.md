# Comparing a single transcript on three laws

Use the [control laws and reference law](result.md#three-distributions-inside-the-named-box). The goal is (3) there. This proof is pointwise in a refined transcript $`\tau`$ giving a blue raw answer on some control. In particular its setup need not be typical. All constants below are uniform for sufficiently large $p$.

## Factoring the transcript

Use the [expanded observations](forcing.md#forcing-a-site). Given all charges and leaf choices, the probability of $`\tau`$ is the product of the following factors. They suffice because the next probe is deterministic given earlier results. Every match includes status requirements for **both** ends, whether inferred or directly read. Duplicate requirements count once.

* A bank with $u$ active slots out of $`2b`$, having $A$ specified active and $C$ specified inactive slots, contributes
```math
\frac{(u)_A(2b-u)_C}{(2b)_{A+C}},\qquad
(x)_a=\prod_{i=0}^{a-1}(x-i).
```
* Conditional on the statuses, a balanced router with $D$ inputs and $t$ disjoint specified pairs contributes $`1/(D)_t`$. The same formula applies with one extra input at the pin under $Q$, since the output ranks are injected uniformly into the $D$ input ranks and the controls never observe an unmatched assembly terminal. Here $D$ includes the pin.
* At a leaf use the exact probability of its pairs and specified unmatched terminals under the uniform injection from the smaller to the larger set, zero if incompatible. With $D$ terminals on the larger side, $d$ on the smaller and $t$ specified pairs, the probability is $`1/(D)_t`$ times the probability that the $`d-t`$ remaining images avoid any specified unmatched terminals. This depends only on counts given the specified statuses. We never differentiate a leaf match factor.

Inconsistent data have probability zero. For a bank put $`t=A+C`$ and at a router count specified pairs and unmatched terminals. Over all factors $`\sum t\le 12p`$. The **touched groups** are those with some observation at a tree vertex or its parent edge, including the neck. Let $T$ be their set, so $`|T|\le 12p`$. Global observations, consisting of intergroup statuses and assembly matches, do not add a group to $T$. For instance an assembly pair using the neck adds its implied neck status to the tree observations even though the pair itself is global.

For an assignment $`\alpha`$ of one charged site and value within each of $j$ specified distinct groups of $T$, and a choice $`\lambda`$ of their leaves, define $`F(\alpha,\lambda)`$ as the product with

* the specified charges on those leaves, every other site zero, in all **tree** factors,
* the **global** factors at $Q$ counts, including the extra input convention at the pin.

This is a numerical product. Its counts need not describe a single board. For either control, conditional on any full placement inducing **exactly** these charges in $T$ and these leaf choices there, one has

```math
\Pr(\tau\mid\text{placement})=F(\alpha,\lambda)\big(1+O(1/k)\big). \qquad (4)
```

Indeed the tree factors are identical. All global banks have parameter $`b_h=B_0 k^3`$ and each assembly has at least the neck. Counts change by $`O(k^2)`$, including the number of inputs to a balanced assembly relative to the reference count. At each affected factor every varying term of a falling factorial stays at least $`b_h/2`$ after the at most $`12p`$ subtractions. There is no support change, since the specified pairs are consistent, no unmatched terminal is specified there and both slot margins are large. The total absolute log ratio is $`O(pk^2/b_h)=O(1/k)`$. This holds for arbitrary distant charges, including those whose paths pass through the probed assemblies. A zero factor in the trees gives zero on both sides.

## Conditioning the pairs

First sample the pairs in one group before truncation. Either prescribe no site, or prescribe the value of a single site, an event of probability $`1/4`$. Its partner is then uniform among the other $`H-1`$ sites. All other pairs have independent fair orientations. Given the pairing and magnitudes, a subtree with $m$ sites has contributions from at most $m$ crossing pairs. Except for the prescribed pair, each contribution is an independent fair sign times a magnitude at most $k$. Pairs wholly inside or outside contribute zero.

For a subtree at height $`2i-1`$ or $`2i`$ above sites, $`m\le 4^i`$. The same estimate holds at the site with $i=0$. A single prescribed contribution is at most $k$. The moment generating function of the remaining sum at argument $v$ is at most $`\exp(v^2 k^2 m/2)`$ by $`\cosh x\le\exp(x^2/2)`$ from the power series. Applying the exponential bound to each tail at threshold $`b_i/4-k`$ gives

```math
\Pr\big(|\text{load}|\gt b_i/4\big)
\le 2\exp\!\left(-\frac{(b_i/4-k)^2}{2k^2m}\right)
\le 2\exp(-c p)
```

for some $`c\gt 0`$, since $`p\ge k^2`$. The first inequality follows by taking $`v=(b_i/4-k)/(k^2m)`$ for the upper tail and its negative for the other. There are fewer than $`2H`$ subtrees at or above site level. Hence in a group the rejected fraction is at most $`\epsilon=4H\exp(-c p)`$ with or without a prescription. In $Q$, any prescribed value therefore has probability at least $`1/8`$. Truncate each group separately. We do not need a high probability of simultaneous success over the whole grid before truncation.

Write $`\Delta`$ for a subtree load minus its value from the prescription alone. Before truncation its mean comes only from the possible opposite partner, so has magnitude at most $`km/(H-1)`$. The second moment is at most $`k^2(m+1)`$ by the independent fair signs conditional on the pairing. Since $`|\Delta|\le 2kH`$, the change of mean under truncation is at most $`4kH\epsilon/(1-\epsilon)`$. This is $`o(k/H)`$. The second moment increases by at most the reciprocal survival factor. It follows that under the truncated law with the same prescription,

```math
|\mathbb E\Delta|=O(km/H),\qquad
\mathbb E\Delta^2=O(k^2m). \qquad (5)
```

These estimates hold also in an unprescribed group, by the same argument. Leaf choices remain uniform and independent of all signs and pairings.

## Domination by the dense law

For any $`\alpha`$ as in (4) average over independent uniform prescribed leaves $`\lambda`$. We prove

```math
\mathbb E_\lambda F(\alpha,\lambda)\le C_0\,8^j Q(\tau) . \qquad (6)
```

Condition $Q$ on these $j$ site values, an event of probability at least $`8^{-j}`$ by group independence, then fix their leaves. It suffices to lower bound the conditional probability of $`\tau`$ by a constant times $`F(\alpha,\lambda)`$. Assume the latter is positive. All factors within the prescribed sites, **including** their incoming banks, are unchanged. Global factors are unchanged as well.

At a vertex in any other site's subtree mark a factor if $`t\gt b/8`$, where $b$ is the parameter of the incoming edge, or if the vertex is a leaf and $`t\gt0`$. This applies to its incoming banks and its router. Require the random path from each such site to its chosen leaf to avoid all its marked vertices. Call this event $E$. At depth $`u=2i-1`$ or $`2i`$ the probability of a given path visit is $`2^{-u}`$, and $`2^u b_{-i}\ge B_0/2`$, also at depth zero. A union bound gives

```math
\Pr(E^c)\le \frac{16\cdot12p}{B_0}+\frac{12p}{4^\ell}\lt\frac12 ,
```

since $`4^\ell=2^{20}k^2`$ and $`p\lt4k^2`$. This bound is joint across the transcript. The event uses only unprescribed leaf choices. Every observed leaf factor and every marked factor is consequently unchanged. Off-path factors at these sites are also unchanged.

Now condition on $E$. At each remaining factor use $`\Delta`$ for the change in its active count or router input count relative to $F$. A reverse bank has change zero. A nonleaf router receives the forward count of its parent edge plus the fixed reverse counts from its children, so its change is exactly the change in the parent load. For all affected factors $`t\le b/8`$. At upper levels this holds automatically since $`b\ge B_0`$. Counts stay well inside their margins by truncation above and by $`b_{-\ell}\ge 1024k`$ below. In particular all varying terms in the log of a falling factorial stay at least $`b/2`$ along the segment joining counts. Each affected factor has log ratio bounded below by

```math
c_f\Delta-O(t\Delta^2/b^2),\qquad |c_f|=O(t/b). \qquad (7)
```

Indeed each log term has first derivative of magnitude at most $`2/b`$ and second derivative of magnitude at most $`4/b^2`$, and the fixed denominator terms cancel. The coefficient $`c_f`$ is determined at the baseline, even if a change happens to be zero. Only factors with no support problem are expanded.

For the upper levels (5) remains valid given $E$. For a factor of an unprescribed site at depth $`2i-1`$ or $`2i`$, also allowing depth zero with $i=0$, its change is either zero or the site's own value times the path-visit indicator. The latter is independent of values under the conditioning and has expectation at most $`4/4^i`$. Apply (5) with $m=1$ to that site to get

```math
|\mathbb E[\Delta\mid E]|=O(k/(H4^i)),\qquad
\mathbb E[\Delta^2\mid E]=O(k^2/4^i).
```

Summing expected log losses in (7) now costs, above and below respectively,

```math
\begin{aligned}
O\!\left(\frac{pk\,2^h}{B_0 H}+\frac{pk^2}{B_0^2}\right)&=O(1),\\[0pt]
O\!\left(\frac{pk}{B_0 H}+\frac{pk^2}{B_0^2}\right)&=O(1).
\end{aligned}
```

For the first line use $`m\le 4^i`$ and $`b_i=B_0 2^i`$. For the second use $`b_{-i}\ge B_0/2^i`$. Both use $`\sum t\le12p`$, $`H=4^h`$ and $`k^2\le p`$. No independence among the changed factors is needed. For the [formal product estimate](Retention.lean), split the falling factorials into individual terms. Each changing ratio is $`1+y`$ or its reciprocal, where $y$ is the signed count change divided by the original term. Here $`|y|\le 1/2`$ since the change is at most $`b/4+k`$, the original term is at least $`b-k-b/8`$ and $`k\le b/1024`$. For each term use cost $`|\mathbb E y|+2\mathbb E y^2`$ on the conditional space. The two lines above bound the sum of these costs, since the original denominator in $y$ is fixed and of order at least $b$. The Lean lemma takes the finite probability weights, these relative changes and their moment bounds. It proves a product expectation at least the exponential of the negative cost sum using $`\log(1+y)\ge y-2y^2`$, $`-\log(1+y)\ge -y`$ and a tangent bound.

Thus convexity of the exponential bounds the expected product ratio from below by $`\exp(-O(1))`$ given $E$. Including $`\Pr(E)\ge1/2`$ and averaging the prescribed leaves proves (6).

## Cancelling one observed charge

Every transcript considered has a [forced site](forcing.md#forcing-a-site). It has zero probability on either control with no charged group in $T$. With exactly one such group, the forced set must be a singleton, fixing the site itself. Otherwise this part of both probabilities vanishes.

Fix its value $s$ equal to $`+k`$ or $`-(k-1)`$ and write $`f_s=\mathbb E_\lambda F(\alpha,\lambda)`$ for this one prescription. On $P$ the chance of placing this value there is $`1/J`$. On $R$ it is $`m_s/J`$ with $`m_s=k`$ or $`k+1`$ respectively. Conditional on this placement, the chance of another charged group in $T$ is $`O(kp/G)`$ by sampling without replacement. This is $`o(1/k)`$ as $G$ dominates every polynomial in $p$. Leaf choices are independent. By (4), the two contributions with exactly this one observed charge are thus

```math
\frac{f_s}{J}\big(1+O(1/k)\big),\qquad
\frac{m_s f_s}{J}\big(1+O(1/k)\big).
```

Subtracting the second divided by $k$ costs at most $`O(f_s/(kJ))`$ in absolute value, including the extra negative site. By (6) this is $`O(Q(\tau)/(kJ))`$.

For either control the chance of at least $j$ charged groups in $T$ is bounded by $`\binom{|T|}{j}((2k+1)/G)^j`$, by a union bound on specified groups. Conditional on any placement of exactly $j$ such groups, sites and values, (4) and (6) cost at most $`2C_0 8^j Q(\tau)`$ after averaging leaves. The total contribution from $`j\ge2`$ is bounded by

```math
O(Q(\tau))\sum_{j\ge2}\left(\frac{C_1 pk}{G}\right)^j
=O\!\left(\frac{p^2 k^2}{G^2} Q(\tau)\right)
=o\!\left(\frac{Q(\tau)}{kJ}\right)
```

in the sense of a uniform coefficient bound, since $`J=GH`$ and $`H=k^6`$. All bounds also give zero when $`Q(\tau)=0`$. Adding the two single-value estimates and this tail proves (3) of [the signed sum](result.md#why-signs-give-a-gain).
