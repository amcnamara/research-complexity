# Counting signed requests on growing sets

The leading coefficient $`1/4`$ of [the balanced construction](transfer.md#from-independent-choices-to-balanced-choices) is also a threshold for a deletion transfer. This note proves the counting step. The [source and predictor](markers.md) allow arbitrary redesign of the vector.

Let $m$ be sufficiently large and $`\ell=\lceil1024\ln m\rceil`$. On $m$ positions consider all unordered pairs $e$. Each has two signs, and at each sign the labels are all $`\ell`$-subsets outside $e$. For each such request, mark either endpoint, both or neither. A request is covered if at least one endpoint is marked. Impose only [the earlier conflict condition](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/criterion.md#endpoint-choices), now with growing labels.

> At distinct $i,j,k$ the positive request on $`\{i,j\}`$ with label $X$ and negative request on $`\{i,k\}`$ with label $C$ cannot both mark $i$ if $`k\in X`$, $`j\in C`$ and $`X\cap C=\varnothing`$.

Let $`R_+,R_-`$ be the coverage fractions within each sign, averaging uniformly over pairs and labels. We prove

```math
\frac{R_++R_-}{2}\le b_m+\frac{1}{m^2(m-1)},\qquad
b_m=\frac12+\frac{\lfloor m^2/4\rfloor}{m(m-1)} .
\qquad (13)
```

Marking every positive endpoint in one part of a balanced partition and every negative endpoint in the other attains $`b_m`$. The proof bounds simultaneous coverage of requests. In the [application](markers.md#prediction) each sign serves a different guard value.

## The cost at one position

Fix a position $i$. For each $`j\ne i`$ let $`a_j`$ be the fraction of labels marking $i$ on pair $`\{i,j\}`$ at the positive sign, and let $`b_j^-`$ be that fraction at the negative sign. We can interchange the signs everywhere below. Write

```math
S=\{k\ne i:b_k^-\gt m^{-3}\},\qquad s=|S| .
```

The following two claims suffice.

1. At least one sign has total marking weight at $i$ at most $`m/32`$, summing over partners.
2. If the negative sign has this small weight, then for **every** set $V$ of at least $`m/4`$ partners,

```math
\sum_{k\ne i} b_k^-\le m^{-2}+\sum_{j\in V}(1-a_j).
\qquad (14)
```

For $`s=0`$ both assertions follow by summation. Assume $`s\gt0`$. For $`k\in S`$ say it has a witness at $j$ when some marking negative label on $`\{i,k\}`$ contains $j$. At most $`m/128`$ partners lack this witness, counting $k$ itself. Otherwise a uniform negative label would have to avoid at least $`m/128-1`$ available partners to mark $i$. Sampling without replacement, its probability of doing so is at most

```math
\exp\left(-\ell\,\frac{m/128-1}{m-2}\right)\lt m^{-3}
```

for large $m$. This contradicts membership in $S$.

Let $`g_j`$ count the elements of $S$ having a witness at $j$. Since $`\sum_j(s-g_j)\le sm/128`$, all but at most $`m/64`$ partners satisfy $`g_j\ge s/2`$. For each such partner define $`t=\ell g_j/(m-2)`$. For a uniform positive label $X$ on $`\{i,j\}`$ the probability of missing all $`g_j`$ positions is at most $`e^{-t}`$.

For each witnessed $k$, fix one negative witness $C$. Conditional on $`k\in X`$, marking $i$ requires meeting $C$ by the conflict condition. Since $j$ is unavailable, $`k\notin C`$ and $`j\in C`$, the conditional probability is at most $`(\ell-1)^2/(m-3)`$ by a union bound. Summing with $`\Pr[k\in X]=\ell/(m-2)`$ gives

```math
a_j\le e^{-t}+t\frac{(\ell-1)^2}{m-3},\qquad
1-a_j\ge \tfrac12\min(t,1).
\qquad (15)
```

Indeed $`1-e^{-t}\ge(1-e^{-1})\min(t,1)`$ by concavity up to one and monotonicity thereafter. The subtracted term is uniformly $`o(1)\min(t,1)`$ since $`t\le\ell`$ and $`\ell^3/m\to0`$. No independence of the witnesses is used.

If $`s\le m/64`$ the negative weight is at most $`s+m^{-2}\le m/32`$. If $`s\gt m/64`$ then on all but $`m/64`$ partners we have $`t\ge\ell/128`$, so (15) gives $`a_j\le1/128`$ for large $m$. The total positive weight is then at most $`m/64+m/128\le m/32`$. This proves claim 1.

On any $V$ as in claim 2, (15) gives

```math
\sum_{j\in V}(1-a_j)\ge
\frac{15m}{128}\min\left(\frac{\ell s}{2m},1\right)
\ge\min(s,m/32)
```

for sufficiently large $m$. The total negative weight is at most both $`s+m^{-2}`$ and, by hypothesis here, $`m/32`$. This proves (14).


## Summing without counting a pair twice

At each position choose one sign of weight at most $`m/32`$ as its minority sign. Call the other its preferred sign. This terminology only records the choice guaranteed by claim 1. Let $U$ prefer positive and $V$ prefer negative, with $`u=|U|, v=|V|`$.

First count one unit for each signed pair having a preferring endpoint. This gives

```math
\binom u2+\binom v2+2uv=\binom m2+uv
```

units, with one unit equal to all the labels of a signed pair. On each cross pair, each sign has just **one** preferring endpoint. Subtract the missing fraction at that endpoint for that sign. On same-part pairs retain the full unit for the preferred sign even if it is partly uncovered. Finally add the total minority weight over all positions. This bounds the total covered units above. Each covered label unaccounted for after subtraction must have a minority mark.

If both parts have size at least $`m/4`$, apply (14) at every position to the opposite part, interchanging signs as needed. The added weights exceed the subtractions by at most $`m\cdot m^{-2}=1/m`$. If the smaller part is below $`m/4`$ then $`uv\le3m^2/16`$. All the minority weights together are at most $`m^2/32`$, which fits within $`\lfloor m^2/4\rfloor-uv`$ for large $m$ even ignoring subtractions. Thus in either case

```math
\binom m2(R_++R_-)\le \binom m2+\lfloor m^2/4\rfloor+1/m.
\qquad (16)
```

Dividing by $`2\binom m2`$ proves (13). This is an average constraint on each deterministic choice of marks, so it also holds in expectation with completely correlated marks.
