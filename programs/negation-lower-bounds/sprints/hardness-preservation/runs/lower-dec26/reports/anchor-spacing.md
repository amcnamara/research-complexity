# How many weights must be tested under a small deletion allowance?

**Supervisor · [family](../../../../../OBLIGATIONS.md) · restricted counting result.** In the [two mask conditions of HOST](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md#restricting-the-possible-erased-positions), decrease the permitted number of deletions from each witness to $B$. This narrows the promise on false words. On any fixed density interval $`[\alpha,\beta]\subset(0,1)`$ with $`\alpha\lt\beta`$, the sharp leading number of tested weights for $`L\ll B\le c-3`$, where $`L/B\to0`$, is

```math
(1+o(1))\frac{m}{B}\ln(\beta/\alpha).
```

Every sequence of lists with one polynomial price in the ambient length obeys the lower bound. Some such sequence attains it. At $`B=c-3`$ even densities from $`1/32`$ to $`1/16`$ require $`\Theta(L\ell^{5/2})`$ tested weights. HOST uses $`O(\ell^{5/2})`$ across the whole upper range with the much larger allowance $`\lceil 2k/\log_2\ell\rceil`$. Both counts are polynomial. The difference concerns how few signed tests on distinct weights would suffice for that proof.

## Why all permitted masks are small

Use [the fixed seed](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ for the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log_2 m)`$. A witness $T$ is the image of the first $k$ evaluation positions under a polynomial over the field of order $m$ of degree below $c$, with $`|T|\ge\lceil k/2\rceil`$.

Every prescribed set of at most $`c-2`$ field elements lies in a witness for all sufficiently large lengths. Assign its distinct elements to that many distinct evaluation positions. Draw uniformly among polynomials satisfying the assignments. Interpolation makes any two remaining evaluations independent and uniform, since the total number of specified evaluations is at most $c$ and each specification has equally many extensions. Each unordered pair of positions collides with probability at most $`1/m`$, including pairs with assigned entries. The expected number of collisions is at most $`\binom{k}{2}/m=O(1)`$. Since the loss in image size is at most the number of collisions, some extension is eligible.

Consequently for integer $`0\le B\le c-3`$ a mask $W$ satisfies $`|W\cap T|\le B`$ for every witness precisely when $`|W|\le B`$. Otherwise extend any $`B+1`$ members of $W$. This uses the universal quantifier over witnesses.

## Price for one weight

Fix $`k\le p\le t\le m`$. The tested weight is $p$ and $`r=t-p`$. Require for **every** $t$-set $Y$ and witness $`T\subseteq Y`$ some listed mask disjoint from $T$ with $`|W\cap Y|=r`$. Impose the preceding universal cap on every listed mask. Let $J$ be the least list length. If $`r\gt B`$ this is impossible. Otherwise, taking infeasible binomials as zero, set

```math
H_w=\frac{\binom{t-k}{r}\binom{m-t}{w-r}}{\binom{m-k}{w}},
\qquad H=\max_{r\le w\le B} H_w.
\qquad
\frac1H\le J\le\left\lceil\frac{4m+2}{H}\right\rceil .
```

For the lower bound fix the size $k$ identity witness. Among uniform $t$-sets containing it, a $w$-mask avoiding it serves fraction $`H_w`$ by symmetry on the other $`m-k`$ positions. A mask meeting it serves none. Sum the fractions. For the upper bound draw a uniform mask of maximizing size from all $m$ positions. For each pair its success probability is

```math
\frac{\binom{t-|T|}{r}\binom{m-t}{w-r}}{\binom m w}
\ge H\frac{\binom{m-k}{w}}{\binom m w}\ge H/2
```

for large lengths, since a random mask intersects a fixed $k$-set with probability at most $`wk/m=o(1)`$. The stated independent sample count misses any fixed pair with probability at most $`\exp(-2m-1)`$. There are at most $`4^m`$ pairs. At $`r=0`$ the empty mask suffices. All choices are nonuniform. Polynomial price for all requested weights is equivalent to a uniform $`-\log_2 H=O(L)`$, since even the total number of weights is polynomial in $L$.

## Spacing at constant density

For $`\alpha m\le t\le\beta m`$ put $`\mu=(t-k)/(m-k)`$. For $`r\le w\le B`$, expansion in falling factorials gives

```math
H_w=\binom{w}{r}\mu^r(1-\mu)^{w-r}\exp(O(B^2/m)).
```

Indeed each of the three falling factorials has initial argument of order $m$ and differs from the corresponding power by at most $B$ factors between $`1-O(B/m)`$ and one. Here $`B^2/m=o(1)`$. If $`0\lt r\le\mu B`$ take $`w=\lfloor r/\mu\rfloor`$. Then $`\lfloor(w+1)\mu\rfloor=r`$, so the displayed binomial mass is at least $`1/(w+1)`$ by the ratio of successive probabilities.

Otherwise for $`\mu B\lt r\le B`$ write $`d(x,y)=x\log_2(x/y)+(1-x)\log_2((1-x)/(1-y))`$ with continuous endpoint values in $x$. The binomial mass is between $`2^{-w d(r/w,\mu)}/(w+1)`$ and $`2^{-w d(r/w,\mu)}`$ by changing the parameter to $`r/w`$, where $r$ is a mode. The exponent $`w d(r/w,\mu)`$ decreases up to $B$, since its derivative for $`w\gt r`$ is $`\log_2((1-r/w)/(1-\mu))\lt0`$. Thus

```math
\log_2 J=B d(r/B,\mu)+O(\log_2 m)
\qquad (\mu B\lt r\le B).
```

The divergence is comparable to $`(r/B-\mu)^2`$ uniformly here by Taylor expansion at equality and compactness elsewhere. As $`|\mu-t/m|B=O(kB/m)=o(1)`$, polynomial price is equivalent to

```math
r\le(t/m)B+O(\sqrt{BL}).
```

In this last equivalence $`L/B\to0`$, so the displayed inequality already forces $`r\le B`$ eventually.

Sum $`1/t`$ over the interval. Its mass tends to $`\ln(\beta/\alpha)`$. A fixed $p$ can cover only $`p\le t\le p+(1+o(1))pB/m`$ by the spacing inequality, uniformly since $`p\ge\alpha m-B`$ for a useful anchor. This contributes at most $`(1+o(1))B/m`$, including the first point. Conversely start at $`p=\lceil\alpha m\rceil`$, cover through $`p+\lfloor(p-k)B/(m-k)\rfloor`$, then use the next integer as the next anchor. All these gaps have $`r\le\mu B`$. Each complete interval has mass $`(1+o(1))B/m`$, and only the last may be truncated. This proves both bounds.

## Scope and checks

In [the boundary argument](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md#only-internal-edges-need-to-be-separated) the false endpoint now needs rejection only within $`B+\lfloor L/\ell^6\rfloor`$ additions of a witness. The positive premise, the need for sources elsewhere and the ordinary size premise for even comparisons remain. The argument here supplies no signed source and gives no lower bound for arbitrary ranks or redesigned circuits. In particular the counting lower bound assumes coverage of every witness incidence, even when the input has no pivotal deletion.

The proof is by hand. Run `python3 -B anchor_spacing.py` in this directory. The [finite check](anchor_spacing.py) verifies extension of all 55 pairs at toy parameters $`(m,k,c)=(11,5,4)`$ and 4,566 counts with $`m\le10`$ by separately varying the set and the mask. These controls test the identities independently of the asymptotic parameter choices.
