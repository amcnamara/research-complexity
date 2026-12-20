# Exact universal coverage by finite binary mixtures

CHECK · `j20-check-universal` · 20 December 2026 · start `255800400`. Independent check of [MIX](j20-mix-universal.md) at `244748bea33119609514ec4c3e5fdf7962b6168d`, equations (1) and (2).

**Verdict.** Confirmed. Let $`2\le k\le N`$ and allow all degree at most $k$ real log interactions on the visible binary cube. The input is any strictly positive table $p$ of total mass one. Count the minimum number $`M(N,k)`$ of labels sufficient in the worst case for an exact mixture, with weights and components designed for the given table. Put $`V=\sum_{j=0}^k\binom Nj`$ and $`t=\lfloor\log_2(\lfloor N/k\rfloor+1)\rfloor`$. Then

```math
 \left\lceil 2^N/V\right\rceil\le M(N,k)\le 2^{N-kt}.
```

**Exposure.** I knew the author's order claim, Montúfar's Theorem 16 and a search excerpt about radius $k$ spheres and Montúfar–Morton Lemma 12. My recorded prediction used disjoint radius-one partitions on $k$ pieces, with quadratic exposure and affine interpolation per piece. This coincides with MIX. I therefore used a separate inverse function argument at zero noise and a polynomial obstruction. The tests were failure of local surjectivity at small positive atoms, uncontrolled exterior terms, missing interactions, and prior containment by a dimension theorem.

## Independent lower bound including limits

Include the constant monomial in each of $m$ components. Exponentiate the real coefficients, absorbing weight and normalization into the constant parameter. The possible output masses have the polynomial parametrization

```math
 Y_x=\sum_{i=1}^m \prod_{J\subseteq\{j:x_j=1\},\, |J|\le k} z_{iJ}.
```

Zero weights can be included by setting a constant parameter to zero. If the normalized outputs cover the open simplex, scaling all constant parameters gives the whole positive orthant. The same implication holds for coverage by limits. For $`mV\lt 2^N`$, the $`\binom{r+2^N}{2^N}`$ monomials in the outputs of total degree at most $r$ map to polynomials of degree at most $`rV`$ in $`mV`$ variables, a space of dimension $`\binom{rV+mV}{mV}`$. For large $r$ this forces a nonzero polynomial relation among the outputs. It persists on limits and cannot vanish on any open orthant. This rules out universal coverage even with divergent parameters at this label count.

## Interior lifting

Partition into cells $C$ with integer nonnegative penalties $`g_C`$ vanishing precisely on $C$ and functions $`f_{Cx}`$ that interpolate unit masses at $`x\in C`$ when restricted to $C$. Both have degree at most $k$. Use one positive unnormalized variable $`q_x`$ per word. For a real scalar $u$ define

```math
 R_y(q,u)=\sum_C u^{g_C(y)}\exp\left(\sum_{x\in C} f_{Cx}(y)\log q_x\right),\qquad F(q,u)=(R(q,u),u).
```

The power of exponent zero is identically one. Integer penalties make this smooth at zero even for negative $u$ nearby. Any negative interpolation coefficients act on strictly positive $q$. Disjointness gives $`R(q,0)=q`$, with no normalization constraint. Thus at $`(p,0)`$ the derivative of $F$ is

```math
 \begin{pmatrix} I & \partial_u R(p,0)\\ 0 & 1\end{pmatrix}.
```

It is invertible regardless of the size of the entries in the last column. Apply the inverse function theorem inside $`q_x\gt p_x/2`$ for every $x$. The image contains $`(p,u)`$ for every sufficiently small $`u\gt0`$, with preimage of the form $`(q,u)`$. For this fixed positive $u$, each summand has a finite degree at most $k$ log potential, including $`(\log u)g_C`$. Its total mass is strictly positive. These totals sum to one and give the mixing weights after normalizing each term. The permissible noise can depend on the full target. A zero target atom would be impossible for a finite mixture of positive components.

For the required cells take $k$ blocks of $`b=2^t-1`$ bits and pin the rest. Label positions within a block by the nonzero binary vectors of length $t$. Every word has a unique center at distance at most one with bitwise sum modulo two of the selected labels equal to zero. Indeed the sum for the given word specifies the unique flip, with zero meaning no flip. At distance $s$ from a center the penalty $`s(s-1)`$ vanishes on the ball. The affine indicators there are $`1-s`$ and the individual disagreement bits. Add penalties over blocks and add the number of disagreements on pinned bits. Multiply the affine indicators over blocks. This gives all individual interpolators, including the cross terms needed for dependent targets. Each cell contains $`2^{kt}`$ words. Since $`2^t\gt N/(2k)`$ and $`V=\Theta_k(N^k)`$, the asserted count is $`\Theta_k(2^N/N^k)`$ for fixed $`k\ge2`$.

**Quantitative cross-check.** The parent also gives an explicit correction. On $`p/2\le q\le p`$ let $`a=\min_x p_x`$ and $`B=(2b-1)^k`$. The absolute sum of interpolators on a block is $`|1-s|+s\le 2b-1`$. Thus at $`u=(a/2)^B a/(8Bm)`$ every exterior term is at most $`u(2/a)^B=a/(8Bm)`$. Its derivative row has absolute sum at most $`2B/a`$ times the term. Total exterior leakage is at most $`a/(8B)`$ with Lipschitz constant at most $`1/4`$ in maximum norm. Subtraction from $p$ preserves the box and yields a contraction. Both proofs give finite parameters for each positive target.

## Earlier statements and scope

[Montúfar, v4, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) asks a containment question for two families. Here the family to cover is the full positive simplex. [Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) already supplies the passage from a simplex face cover to positive mixture containment. [Theorem 16 and Remark 17](https://arxiv.org/pdf/1008.0204v4#page=11) give order $`2^N`$ upper estimates at fixed $k$ and discuss tight cases. Those statements alone do not give the new count. It is a short deduction once one supplies the product cells above.

[Montúfar and Morton, Lemma 12](https://arxiv.org/pdf/1511.03570#page=10) gives independence on radius $k$ balls and [Theorem 16](https://arxiv.org/pdf/1511.03570#page=13) concerns tropical dimension. A whole such ball has $V$ independent columns. A degree at most $k$ penalty vanishing there must vanish everywhere, so for $`k\lt N`$ the ball itself fails the exposure test. One can also get the order by taking balls about the product centers, which cover because each block costs at most one disagreement, and splitting each into $`k+1`$ shells. At distance $j$ the penalty is $`(s-j)^2`$ and the product of the $j$ indicated mismatch bits isolates the word on that shell. Lemma 4 applies directly to that cover. Thus the extra step beyond evaluation rank is elementary. Priority remains unresolved.

The bound saves a polynomial factor in universal count and gives $`N-k\log_2 N+O_k(1)`$ fixed address bits. Count remains exponential. This uses exact table access and unrestricted finite real parameters. It gives no learning time, uniform precision bound, or separation from an efficient direct sampler. Leading densities and the exact integer optimum remain outside this check. Reopen if a cited theorem already states this order, or a proposed restriction removes the needed cross terms or finite target-dependent penalties.

## Verification

[Lean](j20-check-universal.lean) proves the local positive-noise conclusion given an invertible strict derivative, a fixed point at zero and preservation of the last coordinate. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The derivative computation, partition and lower bound are hand proofs. [Python](j20-check-universal.py) runs with `python3.13 -B`. It checks 1,764 identity rows and 20,256 exterior term and derivative estimates exactly for six binary cubes through ten bits with minimum probability below $`2^{-180}`$. It tests an alternating corner of the correction box. It does not compute the implicit solution. The parent controls also replayed.
