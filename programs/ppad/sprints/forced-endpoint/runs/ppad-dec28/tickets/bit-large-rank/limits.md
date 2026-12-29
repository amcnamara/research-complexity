# Two scale checks on the same print

These tests concern the [single-product reduction and its polynomial](path.md). The first gives the correct possible order of a uniform upper bound on the signed mass of one CNF. The second limits one particular use of moments.

## One product can have bias on the target scale

Fix the first $`\lfloor n/2\rfloor`$ bits of $x$ to zero by affine answers. The remaining $`m=\lceil n/2\rceil`$ pairs determine $Q$. Split them into $`b=\lceil m/t\rceil`$ blocks of at most $`t=\lfloor\log_2 n\rfloor`$ pairs for $`n\ge2`$. Require the local dot product to vanish in every block. This is one CNF $F$, using at most $`b\,2^{2t}`$ clauses by forbidding each violating assignment separately in its own block. With block sizes $`t_j`$, independence and the elementary quadratic bias give

```math
\mathbb E_H\sigma F=\Pr_H[F=1]\space
=\prod_{j=1}^b(1+2^{-t_j})/2=2^{-\Theta(n/\log n)}.
```

In fact every choice of the fixed bits admits such a product. Group all $n$ original pairs into blocks of size at most $t$, then use the local product on each block with the fixed bits substituted. This works uniformly without lengthening any clause. Each equation holds with probability at least one half. On each block with a fixed one, the extra independent parity is fair. On any other block the probability lies between one half and one, and is at most three quarters when there is a free pair. At least $`m/t`$ blocks have a free pair.

Thus a bound like $`2^{-\Omega(n)}`$ on all single products is impossible. In the reader model one can also request the local dot products on all original blocks, one ordinary reply per block by the same truth-table construction. XOR of the replies is a free transcript decoder. This costs $`O(n/\log n)`$ without any affine queries. The single-product example only has exponentially small signed mass and does not show constant advantage below that cost.

## Sharp coefficient cost even with distinct indispensable terms

Let $`M=2^d-1`$ grow polynomially in $n$, and suppose $`\ln M=o(L)`$ and $`L=o(M)`$. Consider polynomials $P$ of the **normalized count of hits** in one list of $M$ forbidden patterns. On a particular list below, even mean absolute error at most $`\exp(-L)`$ in approximating no hits forces

```math
\ln\sum_i|[z^i]P(z)|=\Omega(\sqrt{ML}).
```

There is no degree restriction on $P$ in the claim. The [upper construction](path.md#the-coefficient-bound-for-the-discrete-zero-test) has the same order. This limits the proof that bounds each moment separately by the same affine discrepancy. It leaves open estimates exploiting different costs or cancellation across the powers.

Use $d$ free digit bits $`a_0,\dots,a_{d-1}`$ and $`2d`$ more free bits for selectors. They can all come from $y$, even after the half-rank fixing above. For digit $i$, choose $`2^i`$ distinct subsets of size $d$ of the selector bits. There are enough, since even choosing one element from each of $d$ pairs gives $`2^d`$ choices. For each chosen set make a pattern requiring $`a_i=1`$ and all selectors in that set to be one. The patterns are distinct. Each is the unique hit on the assignment with just its digit and its selected bits one. The negation of this list's OR qualifies as an ordinary zero event.

With all selectors one, the count is $`\sum_i 2^i a_i`$. Every integer from zero to $M$ has probability at least $`2^{-3d}`$. Thus the mean error assumption implies pointwise error at most $`\exp(-L/2)`$ on the entire normalized grid for sufficiently large $M$.

Write $`K=\sum_i|[z^i]P(z)|`$ and truncate above degree $`D=\lceil\log_2(1+K)+L\rceil`$. On $`[0,1/2]`$ the discarded part has magnitude at most $`K2^{-D}\le\exp(-L/2)`$. On $`m=\lfloor M/2\rfloor`$ fresh Boolean variables substitute their sum divided by $M$ into the truncation. After multilinearization this approximates NOR with error at most $`2\exp(-L/2)`$ and degree at most $D$. For large $M$ the error parameter lies in $`[2^{-m},1/3]`$. By [de Wolf, Theorem 1](https://arxiv.org/pdf/0802.1816#page=2), $`D=\Omega(\sqrt{ML})`$. Since $`L=o(\sqrt{ML})`$, the claimed coefficient cost follows.

This example has a very small set of relevant coordinates. Exposing them is cheap, and signed cancellation on the other pairs remains available. It is a limit on ignoring the identities of the terms, including in cases with very many simultaneous hits. It gives no obstruction to [the staged argument](tradeoff.md), which uses the identities.
