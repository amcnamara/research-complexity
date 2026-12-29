# One coupling for overlapping counts

**GUARD · reuse · candidate.** The bounds for one count do not by themselves control even the OR of several imperfect comparisons. Here is a joint estimate on the [very same laws](slices.md). It has a different scope from [adaptive disclosure](completion.md).

## Statement

Write $`d=g-1`$, $`N=2M`$, $`c=2^{-16}`$. Choose any $`1\le q\le d^{1/4}`$ and a partition into a raw set $A$ of at most $`cM/8`$ positions and at most $q$ nonempty cells of sizes $`r_j\ge cM/(32q)`$. After the laws and the partition are known, the following coupling of $`U\sim\mu`$ and $`V\sim\nu`$ exists. For every fixed $`0\lt\eta\lt1`$, except on probability $`M^{-\Omega_\eta(d/q^2)}`$,

```math
       U\cap A\subseteq V\cap A,\qquad
       X_j(V)-X_j(U)\ge (1-\eta)d r_j/N
                       \quad\text{for all }j.                      \qquad (17)
```

Here $`X_j`$ counts the selected positions in cell $j$. Both words retain their **actual** laws, including the two span conditions. The coupling may depend on the partition. The laws work for all partitions simultaneously.

Consequently consider arbitrary positive processing of the raw bits in $A$ together with **any number of clipped tests**. Each test uses a score

```math
              Z=\sum_j a_j X_j+H(T\cap A),\qquad a_j\ge0,
```

with an increasing real function $H$, and has a band $`[i,i+w)`$ with

```math
                0\lt w\le(1-\eta)(d/N)\sum_j a_j r_j .
```

Below the band it is zero, above the band (including the right endpoint) it is one. In the band its answer may be **any function of the entire word**, different for every test. Even if one supplies all these bits free, the resulting advantage is at most $`M^{-\Omega_\eta(d/q^2)}`$. In (17), a one on the smaller side forces a one on the larger for each test, simultaneously, so the conclusion follows by monotonicity. This includes arbitrary shared binary gates, all count cutoffs on every union touching at least one large cell, repeated inputs, and arbitrary extra raw access on the prescribed set. The test may be used inside further positive processing of the same signals. There is no restriction on the number of signals sharing one cell.

For instance choose any prescribed raw set of at most $`cM/32`$ positions and up to $`\lfloor(\log_2 d)/4\rfloor`$ arbitrary overlapping exteriors each of size at least $`cM/2`$. Partition the other positions according to the membership vectors. If there are $s$ cells put all those of size less than $`cM/(32s)`$ into the raw set. Use $`q=s`$ as the upper bound on the number of remaining cells. The final raw set has size at most $`cM/16`$ and each exterior includes at least one large cell. Taking $`a_j\in\{0,1\}`$ and counting the remaining designated positions in $A$ gives the single-tie case on **every** such exterior. The example needs no bound on the complexity of the tied positive completions. The stronger weighted statement permits unrelated thresholds after partitioning.

## Coupling counts on uniform slices

We first give the quantile estimate needed for the uniform comparison. In a universe of size $n$ with weights $k$ and $`k+e`$, $`0\le e\le 2d`$, let a block have size $r$. Assume $`k/n\in[0.4,0.6]`$ and $`a=\min(r,n-r)\ge M^{1/3}`$. By a common uniform quantile the two counts $X,Y$ can be coupled to satisfy

```math
       X\le Y,\qquad
       \left|Y-X-e r/n\right|\le2
```

except with probability $`\exp(-\Omega(M^{1/9}))`$. The ordering always holds by the ordinary nested-set coupling, hence also for common quantiles.

To see the second guarantee let $l$ be either $`\lfloor er/n\rfloor-1`$ or $`\lceil er/n\rceil+1`$. Compare the probability of $`X\ge i`$ with that of $`Y\ge i+l`$. In the central range the difference is

```math
       p_k(i)\big(l-er/n+o(1)\big)
```

by (6) and (8), with $d$ replaced by $e$. The additive error in the parentheses is indeed $`o(1)`$ since at most $`O(d)`$ relative errors of order $`O((d+1)a^{-1/3})`$ occur. Those estimates use only separation of the density from zero and one. A nonpositive lower shift is automatic from ordering. In the tails any wrong inequality costs at most $`\exp(-\Omega(a^{1/3}))`$. Under common quantiles each pair of threshold events is nested, so the probability of the wrong difference at a particular cut is just its positive probability excess. Sum over the at most $`O(N)`$ possible cuts.

Expose first the counts in $A$ under the two uniform slices. If $`|A|\ge M^{1/3}`$ use that quantile comparison. Otherwise use a uniform nested extension, for which the chance of at least $b$ new bits in $A$ is at most $`2^d(3|A|/M)^b`$. For the small-$A$ case we take $`b=\lceil\eta d/64\rceil`$. Given both counts, use a uniform common order inside $A$ to choose nested patterns. By (3) we can couple these two patterns to the corresponding **actual** patterns with total mismatch probability at most $`2\cdot2^{-M/60}`$. Draw the completions conditional on the resulting patterns. On a match the residual weight difference per remaining position is at least $`(1-\eta/16)d/N`$ for large orders.

Given a matching pair of patterns in this sense, couple the remaining **uniform** slices sequentially on the cells by common quantiles. Leave one cell for the final residual. At each step the remaining size $n$ is at least $`cM/(32q)`$. The required density range holds except with probability exponentially small in $`M/q`$ by uniform-slice tails on the remaining unions of cells. This holds conditional on the two raw patterns, since the starting density after removing $A$ is in $`[0.49,0.51]`$. If a current difference $e$ on $n$ positions yields $`er/n+\theta`$ new bits on $r$ positions with $`|\theta|\le2`$, the remaining difference per position changes by at most $`2/(n-r)`$. Over at most $q$ steps the total change is $`O(q^2/M)=o(d/N)`$. This keeps $`0\le e\le2d`$ at each step, starting with the actual difference after $A$. Each increment is therefore at least $`(1-\eta/4)d r_j/N`$, including the final residual, except at the stated tail costs. We now have to preserve most of these increments when changing **both** conditional uniform laws to their corresponding sign laws.

## Moving conditional counts only a short distance

Fix a raw pattern, one weight and its sign. Denote the vector law of the remaining cell counts by $\lambda$ under that sign and by $\sigma$ under the corresponding uniform slice. Work on the finite lattice $S$ of feasible count vectors of that total within their capacities. Use maximum distance. Choose

```math
 b=\lfloor\beta d/q^2\rfloor,\qquad
 H=\lfloor cM/(4qb)\rfloor,\qquad R=\lceil C_*q b\rceil .
```

Here $`C_*`$ is a sufficiently large fixed constant depending only on $c$ and then $\beta$ is a sufficiently small fixed positive number depending also on $\eta$. In particular $`b\gg q\log(d+1)`$ with a diverging ratio, uniformly through $`q=d^{1/4}`$.

Independently perturb each coordinate by the angle construction of [the scalar estimate](counts.md#smoothing-with-a-price-relative-to-the-local-probability), with these $H,b$. Map the resulting real vector to a nearest point in $S$, breaking ties deterministically. Denote this random transition by $K$. The movement is at most twice the largest coordinate perturbation since the starting point itself was available. Thus for each $x$,

```math
  K(x,\{y:\|y-x\|_\infty\ge t\})
       \le f(t)=\min\{1,16q(C q b/t)^{2b-1}\}.                    \qquad (18)
```

For every $`B\subseteq S`$ the function $`K(x,B)`$ is a trigonometric polynomial of the angles, even in each coordinate and bounded by one. Its total degree is at most $`q b(H-1)\le cM/4`$. For the analogue of (4) each product of Chebyshev polynomials has coefficient sum at most seven to its total degree after substitution. Each cosine coefficient is at most $`2^q`$, and there are at most $`(cM+1)^q`$ terms. Hence

```math
                 |(\lambda K)(B)-(\sigma K)(B)|\le2^{-M/70}.       \qquad (19)
```

This is one estimate for every set, even though the designer may select an arbitrary upper set or tie response.

Call a vector typical when each coordinate is within $`M^{2/3}`$ of its uniform mean. The atypical mass for both measures is at most $`\exp(-\Omega(M^{1/3}))`$ by the uniform sampling bound, (3) and the density cost $`2^{O(g^2)}`$. Put $`U_0=M^{1/8}`$. For a typical $x$ and any $`y\in S`$ at distance at most $`4U_0`$, the ratio $`\sigma(y)/\sigma(x)`$ is between $`1/2`$ and $2$ eventually. Indeed $\sigma$ is proportional to the product of the cell binomial coefficients. One unit transfer from one cell to another has ratio $`1+O(q M^{-1/3})`$ by cancellation of the common density odds. At most $`4qU_0`$ transfers suffice, staying between the endpoints coordinatewise. Thus typical atoms satisfy

```math
                \lambda(x)\le (C'R)^q\sigma(x)+M^{-\Omega(b)}.   \qquad (20)
```

For this inequality let $B$ in (19) be the radius $R$ ball about $x$. The left perturbed law gives at least half of $`\lambda(x)`$ there. On the uniform side points within $`2R`$ give at most twice $`(4R+1)^q\sigma(x)`$. In shells of radii $`jR`$ to $`(j+1)R`$ through $`2U_0`$ for $`j\ge2`$, use $`2(2(j+1)R+1)^q\sigma(x) f((j-1)R)`$. This is summable within the first term of (20) by (18) and the choice of $`C_*`$. Points farther away contribute at most $`M^{-\Omega(b)}`$ in total.

### Charging the outer ring

For $`B\subseteq S`$ let $`B^t`$ be its closed $t$-neighborhood in $S$. We prove

```math
                  \lambda(B)\le\sigma(B^{2R})+M^{-\Omega(b)}.  \qquad (21)
```

Take $`F=S\setminus B^{2R}`$ and $`C_0=S\setminus F^R`$. If $B$ or $F$ is empty there is nothing to prove. Compare the perturbed masses of $`C_0`$ by (19). Keep as a reserve the full uniform mass on

```math
                    W=\{y\in S:\mathrm{dist}(y,F)=\lfloor R/2\rfloor\}.
```

This layer lies outside $F$, yet has transition probability into $`C_0`$ at most $`f(R/2)\le1/2`$. Thus

```math
\begin{aligned}
 \lambda(B)&\le(\lambda K)(C_0)+
                  \sum_{x\in B}\lambda(x)K(x,S\setminus C_0),\\[0pt]
 (\sigma K)(C_0)&\le\sigma(S\setminus F)-\tfrac12\sigma(W)
                        +\sum_{x\in F}\sigma(x)K(x,C_0).
\end{aligned}
```

It suffices to charge both error sums to the reserve, up to negligible errors. For $`x\in B`$ let $`s=\mathrm{dist}(x,F)\gt2R`$. A lost transition moves at least $`s-R\ge s/2`$. For $`x\in F`$ let $`s=\mathrm{dist}(x,C_0)\gt R`$. A gain requires movement at least $s$. In each case there is a $`y\in W`$ at distance at most $s$ from $x$. Walk by unit transfers to a nearest point of the destination set defining $s$. Every coordinate can stay between its initial and final values, and distance to $F$ changes by at most one per transfer. It must pass through the required distance. This choice of outer region also handles small holes surrounded by $B$.

Atypical points or $`s\gt U_0`$ together give a negligible contribution by (18) and the tail bound. Otherwise charge the point to the $y$ just found. By (20) and local uniform ratios, the total charge per $y$ apart from negligible errors is at most

```math
             4(C'R)^q\sigma(y)
                    \sum_{s\gt R}(2s+1)^q f(s/2).
```

This is less than $`\sigma(y)/2`$ for large orders. Indeed $`f(s/2)\le16q(2Cqb/R)^{2b-1}(R/s)^{2b-1}`$ and $`2Cqb/R\le1/4`$ by choosing $`C_*`$ sufficiently large. The polynomial factors have logarithm $`O(q\log(d+1))=o(b)`$, including the sum estimated by integration. The additive errors of (20) may be summed just once per starting atom since each $x$ is charged once. Even $`(N+1)^q M^{-\Omega(b)}`$ is $`M^{-\Omega(b)}`$ with a smaller constant. This proves (21).

By finite matching, (21) couples $\lambda$ to $\sigma$ at distance at most $`2R`$ except with probability $`M^{-\Omega(b)}`$. For example replicate the atoms according to a common denominator and join copies within the allowed distance. Add dummy right vertices adjacent to all left copies for the rounded-up error allowance, scaling the denominator first so rounding is negligible. Hall's condition for any left subset follows by taking the set of its represented atoms in (21). Match leftover real copies arbitrarily.

Apply these two conditional couplings on either side of the uniform quantile coupling by sampling conditionally on the corresponding uniform vectors. Then sample the masks from their own sign laws conditional on the raw patterns and count vectors. Deviation costs at most $`4R`$ per cell. With $`\beta`$ sufficiently small relative to $`\eta,c,C_*`$, this is at most $`(\eta/2)d r_j/N`$ for every cell. The error costs add to $`M^{-\Omega_\eta(d/q^2)}`$ by the choice of $b$. This proves (17).

[Transport.lean](Transport.lean) checks the clipped implication, quantile density update, reserve inequalities and summing charges through a many-to-one assignment, as well as the conditional step for adaptive disclosure. [transport.py](transport.py) checks 198 nonvacuous lattice neighborhoods, 2,306 charged starting points, 5,496 common-quantile comparisons and 197 antichains. In 529 quantile cases the stated rounded shifts used in the finite test have a positive exceptional mass. The charge by individual cuts covers all of them. The script uses [crossing.py](crossing.py) for uniform atoms. Tail estimates, simultaneous smoothing, geometry and the matching argument are by hand.
