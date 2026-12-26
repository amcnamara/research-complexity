# The number of seed weights at a fixed mask price

**Supervisor · [family](../../../../../OBLIGATIONS.md) · restricted theorem.** Even unlimited deletions on the false side cannot reduce the leading number of weights in [HOST's covering argument](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md#restricting-the-possible-erased-positions). The obstruction comes from serving the positive incidences alone. It holds even if the choice of tested weight can depend on the input and its witness.

Use the [fixed seed parameters](anchor-spacing.md#why-all-permitted-masks-are-small). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$. There are $`m=\Theta(L^2\ell^3)`$ positions. A witness $T$ is the image of the first $`k=\Theta(\sqrt m)`$ field points under a polynomial of degree below $`c=\Theta(k/\log_2 m)`$, subject to $`2|T|\ge k`$. In particular $`c/L\to\infty`$. A **tested weight** is an integer $p$ in one common set of anchors. For each $`2k\le t\le m`$ list masks $W$ on the positions. For each $t$-set $Y$ and each witness $`T\subseteq Y`$, require some listed mask with

```math
W\cap T=\varnothing,\qquad p=t-|Y\cap W|\text{ a tested weight}.
```

For fixed $`A\gt0`$ allow at most $`n^A`$ masks per $t$. The least anchor count is

```math
(1+o(1))\frac{k\log_2(m/k)}{A L}=\Theta_A(\ell^{5/2}). \qquad (1)
```

The upper bound holds even with $`n^A`$ masks in total, one designated anchor per $t$, and the original universal cap $`|W\cap T|\le b_*=\lceil2k/\log_2\ell\rceil`$ for all witnesses. The [smaller cap](anchor-spacing.md) of $`c-3`$ has a different cost. Here $A$ prices the explicit mask lists alone. No test for admissibility is part of a circuit.

## Lower bound without a cap

Put $`a=A\ln 2`$ and $`\eta=\ell^{-1/3}`$. Fix $`\lceil k\ell\rceil\le t\le m`$. Sample a uniform polynomial conditioned on eligibility, take its witness $T$, then extend it uniformly to a $t$-set $Y$. We show that with positive probability **every** listed mask missing $T$ has fewer than $`(a+\eta)Lt/k`$ hits on $Y$.

**Large masks.** If $`|W|k/m\ge(a+\eta/2)L`$, retain any $`w=\lfloor(a+\eta/2)Lm/k\rfloor`$ positions of $W$. Before conditioning, the $k$ evaluations are $c$-wise independent and uniform, by counting the extensions of an interpolation. Write $`\mu=kw/m`$. For even $d$ the indicator of no hits is bounded above by the sum through $d$ of alternating binomial coefficients of the hit count. Indeed at a positive count $x$ the sum equals $`\binom{x-1}d`$ by Pascal's identity. For $`d+1\le c`$ its expectation equals that for independent evaluations. Truncating the independent sum one term later gives a lower bound. Hence the probability of no hits is at most

```math
(1-w/m)^k+\binom{k}{d+1}(w/m)^{d+1}
\le e^{-\mu}+\left(\frac{e\mu}{d+1}\right)^{d+1}.
```

Take $d$ the least even integer above $`10(a+1)L`$. It fits eventually and the second term is below $`e^{-(a+1)L}`$. The probability of ineligibility is $`O(1/k)`$ by the expected collision count $`\binom k2/m=O(1)`$. Thus after conditioning the probability of missing $W$ is $`o(n^{-A})`$, uniformly. Conditioning changes the bound by a multiplicative factor at most $`1+O(1/k)`$.

**Smaller masks.** Condition on any eligible $T$ missing $W$ and write $`X=|W\cap Y|`$. Each specified set of $j$ positions in $W$ is included with probability at most $`(t/m)^j`$, since $`(t-|T|)/(m-|T|)\le t/m`$ and sampling is without replacement. For $`u\gt0`$ expand $`(1+u)^X`$ to obtain

```math
\mathbb E(1+u)^X\le (1+ut/m)^{|W|}
\le\exp\big(u(a+\eta/2)Lt/k\big).
```

Take $`u=\eta/(2(a+1))`$. Using $`\ln(1+u)\ge u-u^2/2`$, the probability of $`X\ge(a+\eta)Lt/k`$ is at most $`\exp(-\eta^2 Lt/(8(a+1)k))=o(n^{-A})`$. Here $`\eta^2 t/k\ge\ell^{1/3}`$.

A union bound proves the assertion. Coverage therefore requires some anchor in $`((1-s)t,t]`$ for each such $t$, where $`s=(a+\eta)L/k`$. Each anchor serves at most $`-\ln(1-s)+O(1/(k\ell))=(1+o(1))s`$ in the sum of $`1/t`$ over those weights. The total mass is $`\ln(m/(k\ell))+o(1)\sim\ln(m/k)`$. This proves the lower half of (1).

## Matching construction

Now put $`s=(a-\eta)L/k`$. From $`p=\lceil k\ell\rceil`$ cover through $`\lfloor p/(1-s)\rfloor`$ and resume at the next integer, truncating at $m$. Each complete interval has harmonic mass at least $`-\ln(1-s)`$ by integration. Below this starting point use the same rule from $`2k`$ with $`s/4`$. This adds $`O(1+(\ln\ell)/s)`$ anchors, negligible in (1).

For each $t$ with assigned $p$ write $`r=t-p`$. At zero gap use the empty mask. Otherwise include each position independently with probability $`r/t`$. For any fixed incidence, the probability of exactly $r$ hits on $Y$ is at least $`1/(t+1)`$ by the binomial mode. Conditional on this event, the probability of missing $T$ is at least

```math
\prod_{i=0}^{r-1}(1-k/(t-i)).
```

In the upper range its logarithm is at least $`-(1+O(1/\ell+s))kr/t`$ by $`p\ge k\ell`$ and $`r/t\le s`$. In the lower range the logarithm is at least $`-2kr/p\ge-ks`$ since $`p\ge2k`$ and $`r/t\le s/4`$. In both cases the joint probability exceeds $`\exp(-(a-\eta/2)L)`$ eventually, as $`\ln(m+1)=o(\eta L)`$.

Discard masks violating the universal cap. The lost probability is at most $`m^c(e k s/b_*)^{b_*}=2^{-\Omega(k)}`$ by $`c\log_2 m\le k/2`$ and $`\log_2(e k s/b_*)=-(3/2+o(1))\log_2\ell`$. Thus $`\lfloor n^A/m\rfloor`$ independent trials per weight suffice. The expected successful count for each incidence exceeds $`3m`$ eventually, so the chance any incidence is missed is at most $`m4^m e^{-3m}\lt1`$. This completes (1).

**Boundary.** The construction is nonuniform. The lower bound prices a sufficient condition requiring every witness incidence. [Only internal boundary edges](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md#only-internal-edges-need-to-be-separated) must actually be separated. A method preserving just one witness for each pivotal winner may escape. Neither the signed sources nor the ordinary size assumption for the even cuts follows.

The proof is by hand. Run `python3 -B anchor_price.py` here. The [integer controls](anchor_price.py) check 384 truncated bounds over all masks on seven positions with 2,352 eligible polynomials among 2,401 at $`k=6,c=4`$, and 4,560 padding moments through ten positions. They test the finite identities only.
