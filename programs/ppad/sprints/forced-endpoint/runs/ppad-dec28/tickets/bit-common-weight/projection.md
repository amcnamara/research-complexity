# A response count on independent rows

Here is a general version of the constraint behind [the two diagonal choices](choice.md). It needs no bound on the number of products, and permits any weight chosen after seeing all the complete trits. Use the [rank definitions](reduction.md#three-ranks-on-the-same-labels) there with $`\ell`$ replies. For a **fixed** unit-diagonal weight $G$, write

```math
S(G)=\sum_{\lambda}\mathrm{rank}_4(G\circ P_\lambda),\qquad
H=G\circ[Q=0],\qquad
m_x=|\{Q(x,y):G(x,y)\ne0\}|.
```

For every independent set $I$ of rows of $H$ and every integer $`j\ge0`$,

```math
S(G)\ge 3^{\ell-j}\sum_{x\in I}
  \max(0,1-(m_x-1)3^{-j}).
\qquad (12)
```

This remains valid for the transposed test. Thus if $R$ independent rows see at most $m$ replies apiece, $`S(G)\ge3^\ell R/(12m)`$, taking $`j=\lceil\log_3(2m)\rceil`$. In particular the gain over the immediate lower bound by the rank of $H$ can itself be exponentially large in the trit count. In (11) the number of replies per row even without using the support of $G$ is at most $`2^t`$. So (12) alone gives the same exponential rate as the exact two-character argument.

Choose a uniform $`j\times\ell`$ ternary matrix $A$ and a uniform independent frequency $u$. Sum the weighted matrices over the list

```math
u+A^\top w,\qquad w\in\mathbb F_3^j,
```

with multiplicities. By character orthogonality the sum is $`G\circ P_u\circ[AQ=0]`$. Each row $x$ equals its row of $H$ whenever the kernel of $A$ misses all $`m_x-1`$ supported nonzero responses there. Each such response individually belongs to the kernel with probability $`3^{-j}`$, so a union bound gives the summand in (12) as a lower bound on the probability of recovering row $x$. All recovered rows in $I$ are independent. On the other hand the expected sum of ranks in the list is $`3^{j-\ell}S(G)`$ since $u$ is uniform. This proves (12) by subadditivity.

The same proof projects an actual completion $R_0$ by entrywise multiplication with that matrix sum. Each recovered row is then its row of the identity. One can therefore replace $I$ in the right side of (12) by the **whole** label set if one multiplies the left side by $`\mathrm{rank}_2 R_0`$. This stronger row count still requires a separate upper bound on the rank sum to certify the bit cost. The projection is auxiliary and is never given to the representation. The expectation and response-support steps are hand proofs.

## A different test for a negative answer

For each square one can instead try to build a block matrix $R$ over four elements with diagonal blocks $`I_s`$ and zero blocks at every reached off-diagonal entry. Give every other block complete freedom. For **every** feasible scalar filter $H$ for the support minimum one has

```math
Ks\le\mathrm{rank}_4 H\cdot\mathrm{rank}_4 R.
```

Indeed multiply the blocks of $R$ by the corresponding scalars of $H$. This yields $`I_{Ks}`$ and is an entrywise product with $H$ tensored with the all-ones matrix of order $s$. This is the complement product argument with [fractional Haemers representations](https://arxiv.org/pdf/1802.00476v2#page=1), here applied to the directed reached pattern.

Consequently a sequence of banks and chosen trees admitting $`\mathrm{rank}_4 R/s\le 2^{o(r)}`$ uniformly on **all** admissible squares would answer the common-weight question negatively after [independent padding](reduction.md#the-change-in-asymptotic-target). The block sizes may depend on the squares. A low ratio does not directly supply one binary leaf, nor any compatible scalar across cuts or histories. Conversely an exponential support saving on even one square excludes such a ratio there. This gives a separate falsifiable test for the remaining question. No low-ratio family is asserted.
