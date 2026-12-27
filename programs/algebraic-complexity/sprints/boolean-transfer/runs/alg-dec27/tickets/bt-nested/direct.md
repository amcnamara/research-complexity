# Direct depth six with one shared data pool

**Candidate, separate from the second-pool construction.** The inner DNF itself gives a stronger bound. The new step is to estimate the cost of a product of sparse tables after averaging. A term with small maximum relative to its mean has two useful properties. Its one-bit biases have small total mass and none of its sparse tables can have very large width. This lets us pay for multiple hits using pairs of free roles.

We use the [local setup](local.md#inner-instance), including (2), and the same graph and charge. There is **no outer encoding** here. Allow any power of two $`N=\Theta(m^2)`$ with $`N\ge2m^2`$. Use either the redundant address map there or ordinary binary words of $`r=\log_2 N`$ bits. In both cases $`K=N+mr=\Theta(m^2)`$, the DNF has at most $`\binom m2 2^{2r}+n2^{(r+1)\Delta}`$ terms of width at most $`(r+1)\Delta`$, and the shifted output is the full coefficient tensor. Write $S$ for formula leaves at ordinary depth at most six. For every $`2^{-hn/12}\le\epsilon\le1`$ and all sufficiently large graphs, the claims are

```math
\begin{aligned}
\log_2 S &\ge \Omega(m) &&\text{with redundant addresses},\\[0pt]
\log_2 S &\ge \frac{h}{40\Delta}\,m\exp(-128\sqrt{\ln m})
&&\text{with binary addresses}.
\end{aligned}
\qquad (7)
```

In particular the first bound gives size $`2^{\Omega(\sqrt K)}`$ down to $`2^{-c\sqrt K}`$ for small fixed $`c\gt0`$. The second gives log-size at least $`K^{1/2-o(1)}`$ on **exactly** the binary family in the [original depth-four test](../bt-depth/depth.md), at the same shifts. The fixed-depth unfolding costs in [the common restriction proof](nested.md#both-outputs) give the same asymptotic exponents for shared gates or wires. We give the argument from the cut functional onward. It builds on [the unreviewed depth-five thinning](../bt-depth/unary.md) and [its overload refinement](../bt-depth/binary.md), without assuming either depth-five conclusion.

## What the syntax gives

Use the pruning and fixed support argument of [the other proof](nested.md#output-and-input-accounting). For a sum output write the formula as $`\Sigma\Pi\Sigma\Pi\Sigma\Pi`$. Each top product partitions all bits into factor scopes. Normalize each factor $`F_j`$ by its maximum over its own raw and data bits. The extracted product of maxima including any outer weight is at most $`M=\binom m2+n`$. After fixing its own raw bits, each such factor is a sum of terms $P$, each a product of nonnegative tables on a partition of its data set $`B_j`$. Each table has at most $S$ nonzero entries since a bottom sum lists explicit monomials. The partition for each term is fixed **before** fixing the raw bits. Each term lies in $`[0,1]`$ by pointwise domination. A term may vanish at some local words.

For a product output the form is $`\Pi\Sigma\Pi\Sigma\Pi\Sigma`$. [The star argument](nested.md#both-outputs) applies directly to inner injections. All the data belong to one root child. Expand its first sum, putting each other child into each product as a selector-only factor, whose whole restricted value is a scalar. The distinguished child's factors are sums of products of unary forms. These meet the same table condition since each form has support at most two.

There are at most $S$ top products. In each, at most $S$ terms are available in total among factors with nonempty data. A term has at most $S$ nonempty subblocks, meaning the scopes of its data tables. We can assume $`S\ge2`$. All scopes, including proper subsets and those with no data, are covered by these conventions.

## Parameters

Choose $`0\lt\theta\le1/16`$ and put

```math
\eta=\frac{\theta h\ln 2}{4096\Delta},\qquad
w=\frac{\eta N}{m}.
```

Let $u$ tend to infinity with $`u\le\eta m/16`$ and $`(m/\eta)2^{-u/2}=o(1)`$. Assume $`S\le2^{u/2}`$, since the desired estimate will be weaker. Define $\rho$ as an upper bound on the probability of any address after fixing at most $`2\theta r`$ bits of that role, with all other bits fair. We need

```math
2^{72/\theta}\rho
\left(\sqrt{\frac{4umN}{\eta\ln 2}}+6um\right)\le\eta .
\qquad (8)
```

We verify the choices at the end. As before let $I$ be the event of injective addresses, and average unused data. Given $I$ the ordered addresses are uniform without replacement.

## One event for all wide subblocks

Let $G$ require that every subblock of width $`b\gt w`$ in the whole formula has at most $`b/2`$ selected locations. For its hit count $a$, expanding over subsets gives $`\mathbb E[2^a\mid I]\le(1+m/N)^b`$. Thus the failure probability is at most $`2^{-b/2}e^{bm/N}\le 2^{-b/3}`$ eventually. There are at most $`S^3`$ subblocks, so $`\Pr[G\mid I]\ge1/2`$ eventually since $`w\ge2\eta m`$. We keep this event separate from all moment estimates.

Fix one normalized top product. Small factors have $`|B_j|\le w`$, medium ones have $`w\lt|B_j|\le\eta N`$, and large ones are larger still. Pay directly for every large factor and any medium factor with more than $u$ live locations. This takes at most $`D=\lfloor1/\eta+m/u\rfloor`$ factors. Expand only those sums, choosing one term from each. A list of such choices, including the identity of each paid factor, is specified by at most $D$ term indices among $S$ possible occurrences in the top product, in fixed order and padded with blanks. There are at most $`(S+1)^D`$ lists. Although the paid set depends on the slice, we will sum upper bounds over the fixed collection of all possible lists.

For a paid term that is nonzero at the local word, divide each subblock table by its maximum and put the product of maxima back outside. That scalar is at most one by disjointness. On $G$ a wide subblock costs at most $`S2^{a-b}\le1`$ in charge. Indeed the sum of all entries after averaging unused bits is at most this number, and point indicators give that cost. On a narrow subblock with $a$ hits, slice all but one to pay $`2^{\max(0,a-1)}`$. Use the same latter estimate on each whole small factor, including a scalar for an empty scope.

For a fixed list, the narrow subblocks of its chosen terms and the small factors form disjoint sets of size at most $w$. Let $C$ count repeat hits among those sets. The cost just estimated is at most $`2^C`$ on $G$. As in [the local bound](local.md#resource-bound), exposing the injection sequentially gives

```math
\mathbb E[8^C\mid I]\le e^{7\eta m}.
\qquad (9)
```

This estimate is unconditional on which factors are actually paid.

## Sampling a term in each medium factor

At any fixed setting of the factor's own raw bits let $p$ be the data mean of a nonzero term $P$, and put $`L=\log_2(\max P/p)`$. Its normalized density $`f=P/p`$ has uniform mean one, and factors into mean-one densities on its subblocks. The local means $p$ sum to at most one, and $`p\le2^{-L}`$.

For a medium factor with at most $u$ hits, discard terms with $`L\gt2u`$ from the following experiment, accounting separately for their charge. Point indicators after averaging cost at most $`2^u p`$ per such term, so the total discarded charge is at most $`t=S2^{-u}`$. On **every** raw word, including collisions, sample a remaining term with probability $`p/(1+t)`$ and put unused probability on a dummy of constant density one. Make the choices independently given the raw words. Do this for **all** medium factors, even those subsequently paid. Otherwise the mask of paid factors could reveal unread bits. The dummy contributes at least $t$ after rescaling.

For a sampled term we have two bounds.

1. Every nonempty subblock has width at most $`2u+\log_2 S\le3u`$. A normalized subblock on $b$ bits and at most $S$ support points has maximum at least $`2^b/S`$. The product of normalized maxima is $`2^L`$, and each is at least one. For the dummy use singleton blocks.
2. Write $`\beta_x=\mathbb E[f z_x]`$ with independent uniform signs $`z_x`$ on $`B_j`$, and $`b_x=\log_2(1+|\beta_x|)`$. The one-bit marginal density has maximum $`2^{b_x}`$, and

```math
0\le b_x\le1,\qquad
\sum_{x\in B_j}b_x\le\sqrt{2L|B_j|/\ln 2}.
\qquad (10)
```

To see (10), orient each sign to agree with its bias and call their sum $Z$. For $`s\gt0`$, Jensen's inequality under density $f$ gives

```math
e^{s\sum_x|\beta_x|}\le\mathbb E[f e^{sZ}]
\le 2^L(\cosh s)^{|B_j|}\le 2^L e^{|B_j|s^2/2}.
```

Optimize in $s$ and use $`\log_2(1+t)\le t/\ln 2`$. If $`L=0`$ the density is one. Summing (10) by Cauchy–Schwarz over any retained medium factors with their sampled labels costs at most $`\sqrt{4umN/(\eta\ln 2)}`$, since their number is at most $`m/\eta`$ and their data scopes are disjoint.

## What repeat hits cost

A medium hit by role $e$ in factor $j$ is heavy if $`u_{ej}\gt\theta r`$, where $`u_{ej}`$ counts bits of $e$ in this factor. All others are light. Write $H$ for the heavy count, $X$ for the sum of the sampled $`b_x`$ on light hits, and $A$ for the number of repeat **light** hits in the sampled subblocks. Count all medium factors, even paid ones. A role has at most $`1/\theta`$ potential heavy factors, each of width at most $`\eta N`$. As each draw has conditional heavy probability at most $`2\eta/\theta`$ on $I$,

```math
\mathbb E[2^{6H}\mid I]\le e^{126\eta m/\theta}.
\qquad (11)
```

A sampled subblock of mean one with a single light hit and no other hits costs $`2^{b_x}`$. An unhit one costs one. Otherwise use point indicators at cost $`2^a`$ for $a$ hits, because the marginal still has mean one. For $a$ consisting of $d$ heavy and $\ell$ light hits in this latter case, $`a\le2d+2\max(0,\ell-1)`$. Thus the sampled charge is at most $`2^{2H+X+2A}`$. Extra hits from the already paid medium factors can only enlarge this bound. Apart from the extracted scalar and the list sum, the charge on $G$ is bounded by

```math
(1+t)^{m/\eta}\,2^{C+2H}\mathbb E_Y[2^{X+2A}\mid\text{raw words}].
\qquad (12)
```

The labels for paid factors integrate to one before adding their nonnegative exponents. No independence between the list choice and the selected locations is used.

## Keep both ends of a repeat

Independently retain each medium factor with probability $`\theta/4`$, giving $J$. A role is free if these factors hold at most $`2\theta r`$ of its raw bits. For the light hits in retained factors from free roles only, recompute $`X_J`$ and $`A_J`$. For fixed raw words and labels, pair each repeat light hit with the first light hit of its sampled subblock. The first may be reused. Conditional on retaining this factor, each endpoint has expected additional exposure at most $`\theta r/4`$ beyond its own at most $`\theta r`$ bits. Both endpoints are free with probability at least half by Markov and the union bound. Each surviving pair contributes a **distinct** repeat in the retained sublist since its later endpoint is distinct and the first survives. The same probability bound suffices for individual hits. Consequently

```math
X+2A\le (8/\theta)\mathbb E_J[X_J+2A_J].
```

By Jensen and then removing the injection condition,

```math
\mathbb E[2^{3(X+2A)}\mid I]\le
2\mathbb E[2^{(24/\theta)(X_J+2A_J)}].
\qquad (13)
```

In the right side allow repeated locations, counting distinct draws even if equal. Fix $J$, reveal all its raw bits and sample just its labels. All other labels sum out because they were sampled on all medium factors on every word. The subblocks, bias vectors and light criteria for $J$ are now fixed. The free addresses are independent with point masses at most $\rho$. Expose them in role order. The increment $V$ of $`X_J+2A_J`$ lies in $`[0,3]`$. By (10) and the at most $m$ previously hit sampled subblocks of width at most $`3u`$ each, its conditional mean is at most

```math
\rho\left(\sqrt{4umN/(\eta\ln 2)}+6um\right).
```

The chord inequality $`2^{(24/\theta)V}\le 1+2^{72/\theta}V`$ and (8) give conditional moment at most $`1+\eta`$. Iteration in (13) gives $`2e^{\eta m}`$ as an upper bound. This step needs conditional increment bounds, not independence of the repeat indicators.

## Combining the estimates

Apply Hölder with three equal exponents using (9), (11) and (13), for each fixed list on the law given $I$. This bounds the expected exponential in (12), including $`2^{C+2H}`$, by $`2e^{45\eta m/\theta}`$. The prefactor $`(1+t)^{m/\eta}`$ is at most two eventually. Use (2) on $G$ and upper-bound nonnegative costs by their unconditional means given $I$. Summing over lists and top products yields

```math
\tfrac12\epsilon 2^{hn/6}
\le4M S(S+1)^D e^{45\eta m/\theta}.
```

Here $`45\eta m/\theta\le45hn(\ln 2)/8192`$. After the shift and polynomial factors, $`\log_2(S(S+1)^D)\ge hn/16`$ eventually. Since $`D\le2m/u`$, we get $`(5m/u)\log_2 S\ge hn/16`$, hence $`\log_2 S\ge hu/(40\Delta)`$.

* With redundant selectors take $`\theta=1/16`$, $`\rho=1/N`$ and $`u=\delta m`$ for $`\delta=2^{-2400}\eta^3`$. The left side of (8) is at most $`2^{1152}(\sqrt{2\delta/(\eta\ln 2)}+3\delta)\le\eta`$. This works at the smaller pool $`N\ge2m^2`$ as well as (1).
* With binary selectors let $`y=\sqrt{\ln m}`$, $`\theta=1/y`$ and $`u=m e^{-128y}`$. Now $`\rho=N^{-1+2\theta}\le m^{-2+4\theta}`$ for large $m$. The left side of (8) is $`O(\eta^{-1/2}\exp((72\ln2+4-64)y))=o(\eta)`$. Both auxiliary conditions on $u$ follow from $`\ln u=y^2-128y`$ and $`1/\eta=O(y)`$.

This proves (7) as a working mathematical argument. It is a bound on a particular formal proof output over a shift window. It gives neither a lower bound for the minimum over all positive shifts nor a reduction from a Boolean circuit for the tautology.
