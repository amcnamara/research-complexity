# A polynomial lower bound at inverse-cubic error

This adapts the published [FIBER spectral comparison](https://github.com/amcnamara/research-complexity/blob/9d02e7ee747f63be8b8cd618ee0882ebdd8b6f0f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber-width/spectral.md). Its single large sound fiber is on the distinct side. Here the accepted fibers consist of **colliding** lists. One such fiber might certify just the first repeated pair. We sum over all accepted fibers and use the pointwise miss bound after averaging over the seed.

Let $`K\ge1`$ bound the number of attainable accepted images for each seed and put $`k=\lceil\log_2 K\rceil`$. Let $W$ bound the number of distinct nonaffine output functions up to complementation per seed. The affine outputs are unrestricted. Under the [ticket assumptions](result.md), for any $a$ with $`5\le a\le m/4`$ and $`\varepsilon\le2^{-a}`$ we get
```math
 m^{2/3}a^{1/3}
 =O\left(k+a+(d+1+\log_2(W+1))\sqrt{W(k+a)}\right). \qquad (1)
```
In particular, at $`a=3w`$, $`k\le w^4`$, $`W\le L=m^{1+o(1)}`$, this implies
```math
 W=\Omega\left(\frac{m^{4/3}w^{2/3}}{(k+w)(d+w)^2}\right),
 \qquad d\ge m^{1/6-o(1)} .
```
The first expression applies also with arbitrarily many affine outputs when $`W\le m^{O(1)}`$. For superpolynomial $W$ that inequality is automatic. The second expression needs the near-linear upper bound on $W$.

## The union cost

Use parity characters on the full binary list. Denote the sum of absolute real Fourier coefficients by $`\|\cdot\|_A`$. Products have norm at most the product of norms by expanding and collecting characters. A joint affine constraint has indicator of norm at most one, by multiplying the individual equation indicators, each a half sum of a constant and a signed character. This covers all affine outputs of one specified image together. Agreement of one other output with a given bit has norm at most $`2^d`$, by summing at most that many disjoint affine path indicators.

Fix a seed and one attainable accepted image. Require the affine constraint and agreement in one representative of each nonaffine class. This tests its full fiber because copies and complements agree automatically. Put $`t=k+a+3`$, rounding up when needed. Approximate the AND of the agreement bits to uniform error $`2^{-t}`$ using a real multilinear polynomial of degree at most
```math
 h=O(\sqrt{Wt}).
```
Indeed use exact AND for at most $t$ bits. Otherwise this is [de Wolf, Theorem 1 and Section 2.1](https://arxiv.org/pdf/0802.1816#page=2). The [FIBER calculation](https://github.com/amcnamara/research-complexity/blob/9d02e7ee747f63be8b8cd618ee0882ebdd8b6f0f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber-width/spectral.md#approximate-that-and-to-high-precision) gives the explicit Chebyshev construction. An empty conjunction uses the constant one.

Each coefficient at degree $j$ has absolute value at most $`2^{j+1}`$ by multilinear inversion on the Boolean cube. There are at most $`(W+1)^h`$ monomials, by padding an increasing list of their indices. After substitution and multiplication by the joint affine constraint the norm is at most $`2^{1+h(d+1+\log_2(W+1))}`$.

Subtract the sum of these approximations from one. The exact fibers are disjoint, including on misses, so this approximates **rejection** with error at most $`K2^{-t}\le2^{-a-3}`$. Average the polynomials over seeds to get $P$. Its norm obeys
```math
 \|P\|_A\le2^B,\qquad B=k+2+h(d+1+\log_2(W+1)).
```
The averaged rejection probability differs from the distinctness indicator by at most $`\varepsilon`$ on every list. Thus $`\|P-\mathbf1_D\|_\infty\le 2^{-a}+2^{-a-3}`$. No step assumes a seed that is simultaneously correct on every input.

## Converting spectral norm to degree

For $`\ell=m/2`$ take an ordered list of $`\ell`$ symbols from an alphabet of size $`\ell`$, presented by one indicator per symbol per position. Place its slots by a uniform injection into the $m$ slots, encoding the symbols by fixed distinct word labels. Fill all unused slots independently with uniform words. Denote averaging over this extension by $T$. A duplicate persists. For a distinct list, the conditional probability $`\rho`$ of remaining distinct depends only on the sizes, and $`\rho\ge1-\binom m2/m^2\ge1/2`$. Hence
```math
 T\mathbf1_D=\rho\,\mathrm{ED}_{\ell}.
```
The uniform pointwise guarantee permits fixed symbol labels here.

A character using $j$ word positions averages to zero unless the placement hits all $j$ positions, an event of probability at most $`2^{-j}`$. For a fixed placement surviving the average over filler words, it is a product of $j$ signs of individual symbols, each linear in that position's indicators. Thus the averaged character has real degree at most $j$ and magnitude at most $`2^{-j}`$ on the promised domain.

Drop terms of $TP$ whose original characters use more than $`\lceil B+a+3\rceil`$ words. This costs at most $`2^{-a-3}`$ in uniform error. Divide by $`\rho`$ to obtain degree at most $`\lceil B+a+3\rceil`$ with error at most $`3\cdot 2^{-a}`$ on every valid indicator matrix.

[Sherstov and Thaler, Theorem 3.3](https://arxiv.org/pdf/1909.07498#page=8) lower-bound the real degree here by $`\Omega(\ell^{2/3}(\log(1/\delta))^{1/3})`$ for $`3^{-\ell}\le\delta\le1/3`$. Our error budget $`\delta=3\cdot 2^{-a}`$ is in range and $`\log(1/\delta)=\Theta(a)`$. This gives (1).

The use of real approximate degree has a limit. Even testing membership in a singleton on $L$ unrestricted bits can require degree of order $`\sqrt L`$ at constant error. Any improvement from a cheaper output test has to use more information about the attainable images or how the encoding produces them.
