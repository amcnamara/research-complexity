# A sufficient test using rarely active contributions

This is a consequence of [the average equivalence (12)](average.md). It gives a quantitative target for replacing full enumeration by a query-dependent joint list. In this test *even the logarithm of the number of terms* need not be paid separately.

Let $E$ be a real matrix space of dimension $`d\gt0`$. On **all** sign inputs suppose one has a finite representation

```math
 W^\top x=\sum_{\ell=1}^N h_\ell(x) v_\ell F_\ell(W) ,\qquad W\in E. \qquad (15)
```

The scalar functions $`h_\ell`$ can be arbitrary. The directions $`v_\ell`$ and real linear functionals $`F_\ell`$ are fixed. Let $`H_\ell`$ be the Shannon entropy in bits of the scalar under uniform independent input signs. Then the proposed lower bound $`T(u)=\Omega(u^2/\log u)`$ implies

```math
 d=O\left(\sum_\ell H_\ell\right) . \qquad (16)
```

In particular a sequence with $`\sum_\ell H_\ell=o(d)`$ would suffice to disprove it. This is a sufficient construction test. We have no implication from (16) back to the unrestricted lower bound.

## Exact grouping with an overflow list

Fix one finite representation and a positive real $`\eta`$. For an integer $b$ tending to infinity take $`p=b^2`$ independent data blocks from $E$ stacked vertically, and all sign inputs to the resulting rows. The new data dimension is $`pd`$. The outputs are sums over the blocks. For each nonconstant term use groups of

```math
 g_\ell=\left\lfloor\frac{b}{H_\ell+\eta}\right\rfloor
```

successive blocks, with fewer than $`g_\ell`$ in a final short group if needed. For large $b$ these lengths are positive. On each full group store a table for those scalar sequences $y$ with probability at least $`2^{-b}`$ under the independent input blocks. The entry for $y$ is the single scalar $`\sum_r y_r F_\ell(W_r)`$ on those blocks. There are at most $`2^b`$ such entries. Store the individual $`F_\ell(W_r)`$ as well. Select **one** table entry on a hit, and on a miss select all individual readings in that group. For the final short group store entries using the same probability threshold and the same miss rule. A constant term may instead be handled by one fixed sum across blocks. Multiply the recovered scalar sums by their fixed output directions and add. The same list works for all outputs. Even the least probable query is answered exactly. No condition on the joint distribution across terms is required.

For clarity write $`Z=-\log_2\Pr(h_\ell(X)=h_\ell(x))`$ at a random $x$, with $X$ an independent copy. This variable has finite support and mean $`H_\ell`$. For a group of $`a\le g_\ell`$ blocks, a miss requires

```math
 \sum_{r=1}^a(Z_r-H_\ell)\gt b-aH_\ell\ge\frac{b\eta}{H_\ell+\eta}.
```

The centered sum has fourth moment $`a\mu_4+3a(a-1)\mu_2^2`$, where $`\mu_i`$ denotes a centered moment of $Z$. Expand and use independence and zero mean. Thus the probability of a miss is $`O(b^{-2})`$ by the fourth-moment bound, even for the final group. The expected cost per group is at most $`1+O(1/b)`$. Constants here may depend on the fixed finite scheme and $`\eta`$.

The new space $`L_b`$ is at most $`Np(2^b+1)`$ and its mean union size $`s_b`$ is bounded by summing the individual expected costs. Since $`p=b^2`$, it follows that

```math
 \limsup_{b\to\infty}\frac{s_b\log_2(2L_b)}p
 \le\sum_{\ell=1}^N (H_\ell+\eta).
```

Apply (12) to these spaces with the same uniform constant, then let $`\eta`$ decrease to zero. This proves (16). In the constructive direction at each finite witness take $`\eta`$ small enough and $b$ large enough for the displayed ratio to be at most twice the entropy sum. It is positive since the sign answers cannot all be constant when $`d\gt0`$. All choices use finite support distributions. The proof of (12) then supplies a fixed worst-case dictionary at the original cubic cap on its stated larger side.

For example, if $N$ scalar functions are indicators with expected number $s$ of active terms, concavity bounds their entropy sum by $`N H_2(s/N)`$, where $`H_2`$ is binary entropy. This is at most $`s\log_2(e N/s)`$ for $`s\gt0`$. Thus it would suffice to have $`s\log(2N/s)=o(d)`$ in this example. Uniformly sparse supports alone do not imply the necessary representation (15).

## Adverse test and limitation

In the common-choice scheme where a slot $h$ selects one of finitely many readings by a symbol $`Y_h(x)`$ and always uses the same output direction, one can group **whole symbols** in this proof. Use $`F_{h,y_r}`$ in place of $`y_r F_\ell`$ and on a miss read the individual chosen labels, storing the original alternatives for each block. For fixed alphabets this changes only the subexponential factor in the storage estimate. The same implication holds with $`\sum_h H(Y_h)`$. For the [parity design](flats.md) the chosen symbol is uniform on the basis signs. But the final tag multipliers vary across independent blocks. When a slot has nonzero entries on several differently tagged positions these output directions can fail to be proportional, so one cannot pull a common direction through the sum across blocks. Already the directions $`(1,1)`$ and $`(1,-1)`$ would need to recover $`(a+b,a-b)`$ from a single scalar on arbitrary independent data $`a,b`$. That has rank two. This prevents treating an arbitrary joint support as a fixed-direction entropy code.
