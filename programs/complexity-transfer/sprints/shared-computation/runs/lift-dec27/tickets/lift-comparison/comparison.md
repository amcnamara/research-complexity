# From capped projections to the two-rail formula test

**Receiving decision.** The cap on small patterns suffices for an exponential lower bound at **every fixed positive erasure rate** when low moments are invariant within $`o(N)`$ blocks. The support itself need have no such symmetries and need not support even pairwise independence with uniform bits. There is also a norm test and a quantitative version for approximate symmetry. Under the cap alone the general formula question remains open here. A [limitation for the prescribed row law](barrier.md) rules out the whole diagonal signed comparison on some admissible examples. It does not rule out changing that law.

## Exact model and prior prediction

Write $`K=\lfloor\delta N\rfloor`$, $`h=\lfloor\eta N\rfloor`$ and fix $`0\lt\delta,\eta,c\lt1`$, $`C\gt1`$. A probability law $`\nu`$ on sign words, supported on $E$, satisfies the cap if $`\nu[x_I=z]\le C2^{-|I|}`$ for every pattern on at most $K$ coordinates. The two inputs at a position indicate the offered signs. At a singleton exactly one is on. On a star both are on. A monotone binary AND/OR formula accepts all singleton words of $E$. Give a uniform word $X$ both signs at a uniform independent $h$-set $J$ of positions. Write $`\pi`$ for this column law and $p$ for its acceptance probability. The question assumes $`p\le2^{-cN}`$. For the word-dependent version the same bound is imposed on $`a_h=\Pr_X[\exists J,\ |J|\le h,\ R(X^J)=1]`$. Since $`p\le a_h`$, every lower bound below from rare average acceptance applies there too. One preassigned mask is a different test.

At the receiving pin `410de1ec66438bdaa7aee8272edc8a611e67811c`, [TRACE](../lift-order/bound.md) uses an upper bound on patterns for an address alphabet, while [MERGE](../lift-completion/kernel.md) uses uniform sign projections and charges a partition, with a [separate physical gate test](../lift-completion/size.md). Only the **form** of the projection hypothesis transfers. Neither the alphabet, the projection order nor a conclusion for overlapping covers transfers automatically.

The supervisor's receiving prediction recorded before this test was

> projecting a degree $d$ homogeneous polynomial onto a random $`\lfloor\delta N\rfloor`$-set loses the reciprocal inclusion probability in the squared norm via Jensen. It can suffice when $`1-\eta\lt\delta`$ with small $`d/N`$. The low-erasure regime is decisive.

For the exact Jensen calculation put $`q_j=\binom Kj/\binom Nj`$. If $P$ is homogeneous of degree $j$ in square-free characters, retain the terms on a uniform $K$-set $I$. Denote the result by $`P_I`$. Then $`\mathbb E_I P_I=q_j P`$, and with $u$ the uniform cube law,

```math
 q_j^2\|P\|_{2,\nu}^2\le \mathbb E_I\|P_I\|_{2,\nu}^2
 \le C\mathbb E_I\|P_I\|_{2,u}^2=Cq_j\|P\|_{2,u}^2.
```

The predicted loss is correct. In this range the actual acceptance obstruction is simpler. With $`n=N-h`$ known positions each projected atom has mass at most $`C2^{-\min(n,K)}`$. Every projected support word there is accepted, by monotonicity. Thus on **each** mask

```math
                  p_J\ge C^{-1}2^{-\max(0,n-K)} .
```

In particular $`1-\eta\le\delta`$ precludes the premise even allowing the one-position rounding loss. The Jensen loss does not supply an exponential gain when $`1-\eta\gt\delta`$.

## A norm test keeping the two errors separate

A law $`\mu`$ supported on **any subset** of $E$ may be used as the row witness. Suppose all square-free polynomials of degree at most $d$ satisfy

```math
 \|P\|_{2,\mu}^2\le A\|P\|_{2,u}^2 .\qquad (1)
```

With $`r_j=\binom{N-h}j/\binom Nj`$ and $s$ the number of rail rectangles in a partition of these rows times the rejected columns, one has

```math
               1\le\sqrt{A p}+\sqrt{s A r_{d+1}/2}. \qquad (2)
```

In particular $`d=\Omega(N)`$ with $`A=2^{o(N)}`$ suffices. More generally both $`Ap`$ bounded away from one on the low side and $`A r_{d+1}=2^{-\Omega(N)}`$ suffice.

To see this, use $`T=\sum_{|S|\le d}x_S y_S`$, where a star has numerical value zero in the polynomial only. Its conditional mean for each row is one. For every row function $f$,

```math
 \sum_{|S|\le d}(\mathbb E_\mu f x_S)^2\le A\mathbb E_\mu f^2 .
```

This is (1) by duality, or apply Cauchy–Schwarz to $f$ and the polynomial with those coefficients. The column monomials are orthogonal with squared norms $`r_{|S|}\le1`$. Hence integrating over all rows and accepting columns costs at most $`\sqrt{Ap}`$ in absolute value by Bessel. In general the columnwise row mean of $T$ can differ from one.

On a rectangle where $`x_i=a,y_i=-a`$ the terms indexed by sets paired by toggling $i$ cancel, except for $`|S|=d,i\notin S`$. Restrict the remaining column monomials by $`\mathbf1_{y_i=-a}`$, giving an orthogonal system of squared norms $`r_{d+1}/2`$ by conditioning on the mask and that sign. Thus absolute signed mass is at most $`\sqrt{A r_{d+1}/2}`$ times the square root of the rectangle probability. Sum by Cauchy–Schwarz over the partition, using total probability at most one. This proves (2). The proof also works with the homogeneous constant at degree $d$ in the second term and the actual squared norm of the columnwise row mean in the first. Summing the Jensen bounds over levels for this mean gives at most $`C\sum_{j\le d}r_j/q_j`$, whereas the squared rectangle factor is at most $`Cr_{d+1}/(2q_d)`$.

If projections are exactly uniform through $K$, the monomials through $`d=\lfloor K/2\rfloor`$ are orthonormal and both means are one. The MERGE argument then gives the stronger $`1-p\le s r_{d+1}/2`$, so even constant rejection suffices. We use the weaker rare-acceptance test when the exact means or orthogonality are unavailable.

## A sufficient regime without exact independence

Partition the coordinates into $m$ nonempty blocks of sizes $`n_1,\dots,n_m`$, writing $`Q=\prod_i(n_i+1)`$. Assume $`2d\le K`$. Let $`\sigma`$ be the law obtained by uniform independent permutations within these blocks applied to $`\nu`$. The cap is preserved. For each sign character of degree at most $`2d`$, suppose its mean under $`\nu`$ differs from that under $`\sigma`$ by at most $`\epsilon`$. We may take $`\epsilon=0`$ if the projections through order $`2d`$ are invariant under those permutations. With $`M_d=\sum_{j=0}^d\binom Nj`$, a valid constant in (1) for $`\mu=\nu`$ is

```math
        A=CQ\left(1+M_d e^{-K^2/(4N)}\right)+\epsilon M_d .\qquad (3)
```

**Orbit bound.** A block-count type has a majority sign in each block, with absolute sign sum $`D_i`$, ties arbitrary. Within each type the law $`\sigma`$ is uniform. Suppose first $`\sum_i D_i\le K`$. In block $i$ prescribe the majority sign on $`D_i`$ fixed sites. Under the uniform law conditioned on this pattern the probability of this type is at least $`1/Q`$. The remaining sites must be balanced in each block, which is a mode of their binomial count. By Bayes' rule the ratio of the type's conditional pattern probability to the uniform pattern probability equals the uniform conditional type probability divided by the uniform type probability. The cap therefore implies that the type mass under $`\sigma`$ is at most $`CQ`$ times its uniform mass. This bounds the density pointwise on these types.

Otherwise choose $`0\le t_i\le D_i`$ with $`\sum_i t_i=K`$. Prescribe the majority sign on $`t_i`$ sites in each block. Given the type, the ratio of this pattern probability to its uniform value is

```math
 \prod_i\prod_{\ell=0}^{t_i-1}
    \left(1+\frac{D_i-\ell}{n_i-\ell}\right)
 \ge \exp\left(\sum_i\frac{t_i^2}{4n_i}\right)
 \ge e^{K^2/(4N)} .
```

Use $`\ln(1+x)\ge x/2`$ on the unit interval, sum the arithmetic progression and apply Cauchy–Schwarz. Thus each such type has mass at most $`C e^{-K^2/(4N)}`$. There are at most $Q$ types. On them use $`\|P\|_\infty^2\le M_d\|P\|_{2,u}^2`$ by Cauchy–Schwarz on the coefficients. Finally changing the law from $`\sigma`$ to $`\nu`$ changes the squared norm by at most $`\epsilon`$ times the square of the coefficient one-norm, since a product of characters has degree at most $`2d`$. This gives (3).

If $`m=o(N)`$ then $`\ln Q\le m\ln(1+N/m)=o(N)`$. Take $`d=\lfloor\tau N\rfloor`$ with $`0\lt2\tau\lt\delta`$ and $`H_2(\tau)\ln 2\lt\delta^2/8`$, where $`H_2`$ is binary entropy. If $`\epsilon`$ is zero or exponentially small, shrink $`\tau`$ further to make $`\epsilon M_d=o(1)`$. Then $`A=2^{o(N)}`$. For **any** fixed $`\eta\gt 0`$ the survival bound $`r_{d+1}\le(1-h/N)^{d+1}`$ now gives $`s=2^{\Omega(N)}`$ from (2) at $`p\le 2^{-cN}`$. Exponentially accurate uniform projections alone also work, using $`A=1+\epsilon M_d`$ directly with the uniform comparison law. The conclusion still holds if the useful row witness obeys these hypotheses after a fixed sign flip in each coordinate.

## Why the regime is nonempty

Take even $N$, $`\delta=1/20`$, $`\eta=1/10`$ and $`C=2`$. Start with the uniform middle slice. On $`j\le K`$ positions any pattern probability relative to uniform is at most the central binomial probability on $`N-j`$ sites divided by that on $N$. By Stirling this is at most $`(1+o(1))/\sqrt{1-\delta}\lt2`$. Preserve all moments through $K$ by a probability mixture on at most $`M_K`$ slice words. Indeed the vector of all these character means is a convex combination of their evaluation vectors with constant coordinate one. While more than $`M_K`$ vectors have positive weight, use a linear dependence to shift the weights until one vanishes without changing the means. The resulting law still has the cap and one-block symmetry through $K$. On this support no pairwise-uniform law exists, since the square of the sum of the signs is identically zero and would have expectation $N$.

Take the disjunction of the corresponding full-word conjunctions. Its adaptive acceptance is at most

```math
               M_K 2^{(H_2(\eta)-1)N}\le
               2^{(H_2(\delta)+H_2(\eta)-1)N}\lt 2^{-N/5}.
```

So the premise is achievable even adaptively. The result forces exponential size for **every** such formula on this support. The [finite checks](orbits.py) include count types, moment-preserving compression, and a replay of signed versus ordinary acceptance.

## Physical gates and the original comparison

The rectangle partition arises from a formula by taking a true child at OR by the row and a false child at AND by the column, with fixed tie breaks. A leaf names a legal rail everywhere in that transcript rectangle. Each leaf occurs once. Thus (2) lower bounds formula leaves, and unfolding gives linear depth. This reasoning does not treat a shared gate as one transcript.

For a circuit with $g$ physical binary gates and depth $D$, the [MERGE cut](../lift-completion/size.md) still applies. Removing wires of $u$ distinct suppliers and leaving paths of at most $v$ vertices gives a partition of size at most $`2^{u+v}`$. Indeed mark the suppliers and output in topological order. Partition by the first marked discrepancy and the row values of preceding marks. There are at most $`2^{u+1}-1`$ classes. Descending from the discrepancy cannot cross a removed wire because it would lead to an earlier marked discrepancy. At most $`v-1`$ choices remain. With $`\ell=\lceil\log_2(D+1)\rceil`$, delete wires in the $t$ smallest classes by the leading differing bit of the endpoint depths. There are at most $`2g`$ wires. The surviving depths still increase when those bits are omitted. Consequently

```math
 \frac{2gt}{\ell}+2^{\ell-t}\ge
 \log_2\frac{2(1-\sqrt{Ap})^2}{A r_{d+1}}
 \qquad (0\le t\le\ell,\ Ap\lt1).
```

If $`r_{d+1}=0`$ then (2) already precludes $`Ap\lt1`$. In the regime of (3) with rare acceptance the right side is linear or larger. Assume $`g\le N^2`$, since otherwise the desired conclusion is immediate. Then $`D=\Omega(N)`$ gives $`\ell=\Theta(\log N)`$. Choosing $`t=\lceil\log_2\ell\rceil`$ gives $`g=\Omega(N\log N/\log\log N)`$. This concerns the physical count, with fan-out free.

In the [earlier mask conversion](../lift-linear/masks.md) for arity $k$, a binary rectangle DAG with $`s_0`$ physical vertices gives at most $`(2k+1)s_0`$ gates. When the full comparison domain has an exponential lower bound, the return inequality there forces exponentially small mask acceptance for a sufficiently small fixed positive rate, assuming bounded arity and $`s_0\le N^2`$. Hence the same superlinear bound applies to $`s_0`$ **if** the easy sign domain supports a witness as above at linear order. The polylogarithmic order and different alphabet in TRACE's specific example do not supply this premise.
