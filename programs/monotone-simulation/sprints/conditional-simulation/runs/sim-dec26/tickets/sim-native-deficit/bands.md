# A central band tests both losses from pattern fixing

The [rare threshold test](spike.md) can be strengthened. Here the thresholds have asymptotically **maximal** uniform influence, every input is in an active block, and both the local comparison and the cost of fixing patterns are sharp up to constant factors. At the largest parameter in this construction every word has many simultaneous pivots.

Let $k$ be even, $`P=k^2`$. Use $k$ disjoint blocks of $k$ bits, sorted and duplicated as [in the control](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/checks.md#disjoint-sorted-blocks). The arity is $k$, mass is $`2|x|`$ everywhere and the cost is at most $`2k^3`$ binary gates. For an integer $`0\le s=o(\sqrt k)`$ let $`w=2s+1`$ and require both copies of rank $`t=k/2-s`$ in each block. Let $Q$ be uniform on the family where **all** counts are in $`[t,k-t]`$. It satisfies the one fixed conjunction.

For $n$ independent fair bits let $`M_n`$ be the largest probability of an interval of $w$ consecutive ranks. A maximizing interval is centered at $`\lceil n/2\rceil`$ by symmetry and unimodality, allowing endpoints outside the count range. Write

```math
D_0=-\ln M_k=\ln(\sqrt k/w)+O(1),\qquad A=D_0+1 .
```

Indeed every rank in the band has mass $`(1+o(1))\sqrt{2/(\pi k)}`$ by Stirling's formula, uniformly for this radius. The full deficit is $`D_0 P/k`$.

## Every projection

For $`n\ge1`$,

```math
M_{n-1}\le(1+1/n)M_n.
```

Take the maximizing interval for $`n-1`$ centered at $`c=\lceil(n-1)/2\rceil`$. Under the $n$-bit law conditioned on this interval the mean is at least $`c\ge(n-1)/2`$. For equal offsets from $c$ the larger rank has at least as much mass as the smaller, taking missing ranks to have zero mass. At rank $j$ the ratio of the $`(n-1)`$-bit mass to the $n$-bit mass is $`2(n-j)/n`$. Averaging proves the recurrence.

Fix any $r$ bits of one block. The likelihood ratio of any pattern under $Q$ relative to fair bits is at most

```math
\frac{M_{k-r}}{M_k}\le
\min\left(\exp(D_0),\frac{k+1}{k-r+1}\right)
\le\exp(Ar/k). \qquad (14)
```

For the last inequality take $`A\ge2`$, which eventually holds. For $`r\le k/2`$ use $`-\ln(1-r/k)\le 2r/k`$. For $`k/2\lt r\le k(1-1/A)`$ the rational bound is at most $`A\le\exp(A/2)`$. Above that range the first bound suffices. Independent blocks multiply the ratios, proving [the pattern condition (1)](spike.md) on the entire cube with this $A$. The full projection onto one block already needs parameter at least $`D_0`$.

## The whole derivative sum

Let $I$ sum the insertion indicators over required positions and all inputs. Write $`p_t=\binom kt2^{-k}`$. The uniform contributions at $t$ and $`t-1`$ for one rank are equal. Under $Q$ only the first contributes. Therefore

```math
\mathbb E_U I=4ktp_t,\qquad
\mathbb E_Q I=2ktp_t/M_k,\qquad
\frac{\mathbb E_Q I}{\mathbb E_U I}=\frac{\exp(A)}{2\mathrm e}. \qquad (15)
```

Each individual uniform influence sum is $`2tp_t\sim\sqrt{2k/\pi}`$. For any increasing Boolean function this sum is twice its covariance with the sum of the $k$ signs. It is maximized by taking the function high exactly on the positive sums, with ties arbitrary subject to monotonicity. That central threshold has the same asymptotics. Thus omitting outputs with small uniform influence cannot remove this loss.

## What any pattern fixes must spend

Allow arbitrary bit fixes preserving a nonempty family, even with further discards. If the resulting law satisfies (1) with parameter $`A'`$ at the **original** scale $k$, let $l$ be the number of live bits in any one block. Its support still lies within at most $w$ ranks. Hence

```math
1\le\exp(A'l/k) M_l
\le\exp(A'l/k)\frac{2w}{\sqrt{l+1}},
\qquad
\frac{l+1}{k}\le 4\exp(2A')\frac{w^2}{k}.
```

Here we used the central binomial bound, which also follows by induction for even $l$ using the ratio $`(l+1)/(l+2)`$ of successive even central probabilities, and then bounding the odd cases by their preceding even cases. For any fixed $`0\lt\epsilon\lt1`$, taking $`0\le A'\le(1-\epsilon)D_0`$ leaves only an $`O(\exp(-2\epsilon D_0))`$ fraction of labels free. The total original deficit divided by $`A/k`$ is already $`(1-o(1))P`$. This shows how the bound on the number of fixes can be saturated.

Take $`f_k=\sqrt{\ln k/\ln\ln k}`$ and an odd $`w\sim\sqrt k\exp(-f_k)`$. Then $`D_0=f_k+O(1)`$. Equations (14) and (15) preclude a comparison polynomial in $A$ at this scale on the basis of acceptance and projection bounds. The typical pivotal count here is small relative to $P$, since its expectation is $`ktp_t/M_k=O(P/w)`$. This is **not** a counterexample to the requested simultaneous deficit.

At the endpoint $`w=1`$, every word has $`P/2`$ pivotal labels and $`D_0=(\ln k)/2+O(1)`$. Thus even imposing many simultaneous pivots cannot make a polynomial comparison valid uniformly through that larger scale. The smaller parameter regime remains a distinct question. The obstruction concerns direct comparison and fixed-scale pattern fixes. [The deletion argument](deletions.md) does not use those fixes.

Run `python3 -B bands.py` for [integer tests](bands.py) of the recurrence, maximizing intervals, product bound and layer masses for seven choices up to $`k=2048`$. For each it also computes the largest residual dimension allowing the band to have fair mass at least one half. The asymptotic statements are hand proofs.
