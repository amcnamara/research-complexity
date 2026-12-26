# Two lower bounds with all feedback retained

This is an independent derivation for `cr-poisson-review`. The two ingredients are a balanced partition made from pairs of sites and an information threshold for comparing two adaptive observation laws. I reuse the [seven-site input](https://github.com/amcnamara/research-complexity/blob/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-timing/lower.md#different-masses-with-equal-expected-counts) from my earlier review for Bernoulli counts. Here I work directly with the Poisson likelihood.

## Common estimates

Write $D$ for the worst expected sum of durations of any successful policy. Assume it is finite. Include all independent random tapes in the record, or equivalently fix them for the information calculations and then integrate. Initially truncate to a finite number of shots, pad after stopping and assign any fixed answers if unfinished. Since durations are positive integers, the additional failure probability is at most $D$ divided by the horizon. All bounds are uniform in this horizon. Poisson observations are countable even at a fixed horizon.

All active sites below have masses between constant multiples of $`1/n`$, damping $`3/2`$ and allowed efficiencies. Inactive sites have zero mass. Put $`u=t/n`$. On active sites $`q_i(t)\asymp u`$, and two types with the same product $`\eta_i p_i`$ have responses differing by $`O(u^2)`$. Indeed, for $`z=4(\arcsin\sqrt p)^2=4p+O(p^2)`$ and roots $`r\lt R`$ of $`x^2-\gamma x+z=0`$,

```math
 Z(t)=\frac{R e^{-rt}-r e^{-Rt}}{R-r},\qquad
 1-Z(t)=z\int_0^t\frac{1-e^{-\gamma(t-s)}}{\gamma}Z(s)\,ds.
```

Here $`r=O(1/n)`$ and $`e^{-rt}\le Z(t)\le1`$, so $Z$ stays bounded below for $`t\le n`$. The integrated kernel has order $t$ for $`t\ge1`$. Replacing $Z$ under the integral by one costs $`O(u^2)`$ in the response, leaving a common leading term at matched products. See also [the earlier physical check](https://github.com/amcnamara/research-complexity/blob/e5bcd2f8108c159c16ca6eefec19f525bdfbf503/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-late/exposure.md#physical-experiment).

For positive Poisson means $a,b$ the log likelihood ratio at count $l$ is $`l\log(a/b)+b-a`$. Thus in nats

```math
 \mathrm{KL}(\mathrm{Pois}(a)\Vert\mathrm{Pois}(b))
 =a\log(a/b)+b-a\le (a-b)^2/b .
```

[PoissonReview.divergence](Adaptive.lean) checks the inequality. In every comparison the active support stays fixed. A pool with $k$ active sites has reference intensity at least $`c k u`$ if $`k\gt0`$. For $`k=0`$ its observation is identically zero and costs no information. At each common history the two divergences add by conditional independence. The duration is paid just once. Factoring the likelihood of the full history into its conditional count laws and taking expectation gives the sum of these divergences on the true paths. Designs, stopping and decoding have the same rule at each common history.

Two reusable facts follow.

1. For independent hidden variables $`S=(S_l)_l`$ and observed record $Y$, the chain rule and independence give $`I(S;Y)\le\sum_l I(S_l;Y\mid S_{-l})`$. Each term is bounded by the average record divergence when resampling $S_l$ independently, by convexity in the reference law. Thus we can sum the costs of all single replacements at the **same** true history. The statement also holds conditional on fixed external signs if the hidden variables remain independent.
2. In both experiments use $`g=d/2`$ independent fair signs, each swapping the larger and smaller mass of a pair of cells. If the mass gap in a pair is $`\delta/g`$, the distance between two exact vectors of all union answers in maximum norm equals $`\delta`$ times the fraction of flipped signs. Take the union of cells gaining mass. Decoding to a nearest exact vector incurs sign error fraction at most $`2\epsilon/\delta`$ on success. The mean fraction is at most $`1/3+2\epsilon/\delta+o(1)`$ as the horizon grows. This uses joint accuracy for a single partition without requiring the proposed answers to be additive.

## Disclosure after acquisition

Put $`m=\lfloor n/d\rfloor`$. Give each of the $g$ logical cell pairs $m$ disjoint physical pairs of sites. Within a physical pair use

```math
 (p_H,\eta_H)=\left(\frac{6}{5dm},\frac12\right),\qquad
 (p_L,\eta_L)=\left(\frac{4}{5dm},\frac34\right).
```

These products match. Mass totals one, with the $`n-dm`$ remaining positions inactive and assigned to distinct cells. Since $`n/d\ge4096`$, these sites and all sites below obey the cap for sufficiently large $n$.

For each physical pair draw an independent fair swap bit $W_{jl}$ specifying which position goes to the first cell and which to the second in pair $j$. Put the heavy site in the first cell if the logical sign $`\sigma_j`$ is positive and in the second otherwise. In sign notation the physical placement is $`S_{jl}=\sigma_j W_{jl}`$. Thus the *physical* placements are independent uniform signs before seeing the swaps. The partition depends only on the swaps, and the data and experiment tapes are independent of the swaps given the physical input during blind acquisition. Reveal even the entire swap table at decoding.

The cell mass gap is $`2/(5d)`$, hence $`\delta=1/5`$. For large horizons the mean sign error is below $`2/5`$. With $h$ binary entropy in nats, subadditivity of conditional entropy and concavity give

```math
 I(S;Y)=I(\sigma,W;Y)\ge I(\sigma;Y\mid W)
 \ge g(\log 2-h(2/5)).
```

Indeed each sign given the record and swaps is determined by its decoded value and one error indicator. The equality uses the common likelihood for worlds producing the same physical placements. It can fail if the design uses the partition. At no point do we need a record to work for several partitions at once.

Resampling one physical placement changes the mean of any touched pool by $`O(u^2)`$. There are at most $k$ such placements in a pool with $k$ active sites. The sum of divergences is at most $`C k u^4/(k u)=C u^3`$ there. Consequently

```math
 I(S;Y)\le C\mathbb E\sum t^3/n^3\le C T^2 D/n^3,
 \qquad B=\Omega(d n^3/T^2).
```

This simpler balanced construction uses the fixed small tolerance in this assignment.

## Disclosure before acquisition

Fix a balanced partition. Each cell has $`b=\lfloor n/(7d)\rfloor`$ seven-site blocks, with unused positions inactive. Pair the cells. An independent fair sign in each pair chooses the ordering of types A and B. Independently in each block draw a uniform set of four positions. Write $S$ for all such choices in this experiment, $S_j$ for those in cell pair $j$. With $`a=2/(119db)`$ use the following table from the earlier check.

| Positions | A, mass and efficiency | B, mass and efficiency | Score |
|---|---|---|---:|
| Chosen four | $`(9a,1/2)`$ | $`(8a,9/16)`$ | 3 |
| Other three | $`(8a,3/4)`$ | $`(9a,2/3)`$ | −4 |

The totals are $`60a,59a`$ per block, with product $`\eta p`$ fixed at each position across types. These totals give unit mass and $`\delta=1/119`$. At the two different masses the sums of efficiencies are respectively $2$ and $`9/4`$ in both types. Hence the whole-block intensity is exactly unchanged at every duration. A reversal changes the two kinds of individual intensity by a common multiple of the scores, of size $`O(u^2)`$ for the multiplier.

In one pool let $k_j$ count active positions in pair $j$ and $V_j$ sum their scores with those of the second cell negated. Omit zero counts in denominators. The KL between current observations under reversal of sign $j$ with layout fixed is bounded by

```math
 C u^3 V_j^2/k\le C' u^3 k_j^2/k .
```

For testing only, include the layouts, tapes and other signs in the record. The actual design has no such access. Average TV distance between neighbors over a uniform sign choice, a uniform reversed index and the layouts and tapes must exceed $`1/8`$ for sufficiently large horizons. Otherwise fair testing would give mean error at least $`7/16`$, contradicting $`1/3+238/4096+o(1)`$.

Since $`\sum_j k_j^2/k\le14b`$, the same average of record KL is at most $`C D T^2/(d^2 n^2)`$. Using $`\mathrm{TV}^2\le\mathrm{KL}/2`$ gives $`D=\Omega(d^2 n^2/T^2)`$. The TV inequality follows by projecting onto a maximizing event and bounding the second derivative of binary divergence in its first argument below by four.

## Stop a comparison according to its accumulated information

The previous estimate would allow large scores in carefully chosen pools for every pair. To charge selection, first fix the signs and tapes. Use the complete **observable** transcript $Y$ without $S$. Replacing one block's layout alters a touched pool mean by $`O(u)`$, at cost $`O(u/k)`$. At most $k$ blocks touch it. The replacement argument, then averaging over signs and tapes, gives

```math
 \sum_j I(S_j;Y\mid\sigma,\mathrm{tape})\le I(S;Y\mid\sigma,\mathrm{tape})
 \le C D/n.
```

Here the first inequality follows from independence of the layouts and subadditivity of their posterior entropy.

For a sign neighbor comparison with layout given to the test, let $K_j$ be the sum along the full path of the local KLs in the true-to-neighbor direction. At fixed endpoints this sum is predictable shot by shot. In an auxiliary comparison stop **before** the next shot would take this sum above a fixed $`\kappa\gt0`$. The stopped KL is at most $`\kappa`$ by the chain rule. Therefore at these endpoints

```math
 \mathrm{TV}(P,Q)\le \sqrt{\kappa/2}+\Pr_P(K_j\gt\kappa).
```

Indeed, intersect a maximizing positive-difference event for the original laws with the event of no early stop. Its difference on this intersection is bounded by TV of the stopped records, using a flag for early stop. On the remainder only the true-law probability is needed. This construction changes the testing comparison alone.

For one realized full transcript $y$ and one pool occurrence, write

```math
 F=\frac{V_j^2}{C_0 k_j},\qquad a_i=\frac{C_1 T^2}{\kappa n^3}\,t\,\frac{k_j}{k}.
```

Use zero terms when $`k_j=0`$. Here $i$ indexes occurrences, including both pools. The charges $a_i$ are fixed by $y$, since the active positions are fixed. For large enough $C_1$, the local divergence bound implies pointwise in $S$ that

```math
 Z_j=\mathbf1_{\{K_j\gt\kappa\}}\le\min\left(1,\sum_i a_i F_i\right).
```

The reference mean can depend on other layouts. Use the indicator that the **upper bound** $`\sum_i a_i F_i`$ exceeds one in place of $Z_j$ below. This larger event depends only on $S_j$ and $y$ at fixed signs and tapes.

Under a fresh prior layout for $S_j$ with $y$ held fixed, each block's score sum in that pool is centered. A block contributing $l$ positions has range at most $`7l`$ with $`l^2\le7l`$. The sum of squared ranges is at most $`343 k_j`$. The log moment generating function for a centered variable of range $r$ is at most $`r^2 s^2/8`$ at argument $s$, since its second derivative is a tilted variance at most $`r^2/4`$. Independence and optimization in $s$ give the two-sided tail $`2\exp(-2v^2/(343 k_j))`$ at magnitude $v$. Taking $`C_0=343`$ and integrating the tail gives $`\mathbb E_{\rm prior}\exp F_i\le3`$.

Let $`D_j(y)`$ be posterior KL from the prior on $S_j$. Changing measure gives $`\mathbb E_{\rm post}F_i\le\ln3+D_j(y)`$ for every occurrence. Consequently for every $`r\gt0`$,

```math
 \Pr(K_j\gt\kappa\mid y,\sigma,\mathrm{tape})
 \le \frac{\sum_i a_i}{r}+r(\ln3+D_j(y)).
```

If the sum of charges exceeds $r$, the first term suffices. Otherwise use the second term. [PoissonReview.tilted and crossing](Adaptive.lean) check this step on the finite layout space. No bound on the number of possible transcripts enters. In particular we have separated the realized sum of charges from the realized posterior divergence without assuming their independence.

On a common path, $`\sum_j\sum_i a_i\le 2 C_1 T^2\sum t/(\kappa n^3)`$. Average over the original paths, layouts, signs, tapes and comparison index to obtain

```math
 \overline{\mathrm{TV}}
 \le \sqrt{\kappa/2}
       +\frac{2 C_1 T^2 D}{r\kappa g n^3}
       +r\left(\ln 3+\frac{C D}{gn}\right).
```

Choose $`\kappa`$ a small absolute constant and $`r=c_0 T/n`$ for a small absolute $c_0$. Since $`T\le n`$, the bound is at most $`1/8`$ if $`D\le c g n^2/T`$ with $c$ sufficiently small. This contradicts testing and proves the second constraint. Together,

```math
 E=\Omega\left(\max\{d^2 n^2/T^2,\ d n^2/T\}\right).
```

The argument permits unbounded realized Poisson counts, arbitrary feedback and unbounded stopping times of finite expected duration. It bounds actual accumulated information in a comparison by a score depending on **one** pair's layouts. Conditioning on all layouts when pricing how the design selects scores would defeat that calculation.
