# Removing the error allowance and taking the limits

Write $`T_P(n),T_Q(n)`$ for the minimum worst path costs in the [assigned hidden](prediction.md) and independent experiments at a **fixed** $`0\lt\eta\le1/20`$, using only even sizes. An infeasible size costs infinity. Write $`\rho_J(n)=T_J(n)/(2Bn)`$ for reads per site in experiment $J$. Then

```math
\lim_{\substack{n\to\infty\\[0pt]2\mid n}}\rho_P(n)
=\lim_{\substack{n\to\infty\\[0pt]2\mid n}}\rho_Q(n)
=\inf_{k\text{ even},\,k\ge2}\rho_Q(k)=:\rho. \qquad (7)
```

In particular equality holds for each such slack before taking any small-slack limit. The proof neither assumes subadditivity of hidden matching costs nor takes an infimum of them. Two ladders always form a known pair, and copies of that experiment are not available by cutting up a larger hidden instance.

## A strict margin at the same rates

For sufficiently many ladders $r$ there is a protocol in either experiment with error at most $`1/3-\gamma`$, where $`\gamma=\eta/8`$, and cost per site bounded by

```math
C_\eta=\left\lceil\frac{\log_3(32B/\eta)}{\log_3(2/\sqrt3)}\right\rceil .
\qquad (8)
```

Ignore side information. Read one anchor and a spanning tree per ladder, each $`C_\eta`$ times in the first list. A majority is wrong with probability at most $`(\sqrt3/2)^{C_\eta}`$ by the binomial Chernoff bound, including ties. Thus every particular ladder is recovered except with probability at most $`\eta/16`$ by a union bound over its $`2B`$ decisions. Use only the empty second list.

Compress the estimated $`M=2Br`$ bits by a binary Hamming cover of radius $`j=\lfloor M(1/3-\eta/4)\rfloor`$. Take $`\lceil(M+1)2^M/\binom Mj\rceil`$ independent uniform centers. Each word is missed with probability at most $`\exp(-M-1)`$, so some choice covers all words. Its padded index takes at most $`M(1-H_2(1/3-\eta/4))+O(\log M)`$ bits by Stirling, within $`\lfloor M(1-H_2(1/3)+\eta)\rfloor`$ eventually since the entropy derivative here is at most two. Uniformly shift positions cyclically and mask the estimate with fresh independent uniform bits before covering, and invert at the reader. Conditional on any estimate, the masked word is independent of the shifted query, which is uniform. Thus a fixed site incurs additional error at most $`j/M`$. The total is at most $`1/3-3\eta/16`$, as needed. No success flag is sent.

## Using only independent blocks

In the independent experiment, concatenate protocols on disjoint even blocks. Join the first lists, select one tuple of second lists, and concatenate the reports at fixed offsets. The menu size is at most the product, and length and worst reads are at most the sums. Floors of the two linear bit budgets are superadditive. A public uniform permutation before allocation, inverted at the reader, gives every fixed ladder the size-weighted mean of the block **error bounds**. For each permutation the inputs on its blocks are fixed and each block guarantee is pointwise. No uniform prior is used for this mixing.

For both directions take $`r_n`$ to be the least even integer at least $`\sqrt{3n/2}/\gamma`$. At fixed slack this tends to infinity and is $`o(n)`$. In particular (8) applies to all even remainders at least this large, eventually.

* **Lower bound on hidden costs.** Simulate a hidden protocol of size $n$ in the independent experiment by [equation (5)](simulation.md). Adjoin $`r_n`$ independent ladders served by (8) and permute as above. The excess error on the first block times its size is at most $`\sqrt{3n/2}`$, covered by $`r_n\gamma`$. This gives a legal protocol at the larger size. Hence

```math
\rho\le \rho_Q(n+r_n)\le
\frac{n\rho_P(n)+r_n C_\eta}{n+r_n}
\le \rho_P(n)+\frac{r_n}n C_\eta. \qquad (9)
```

* **Upper bound on hidden costs.** Fix any feasible independent even size $k$. For large even $n$ use $`\lfloor(n-r_n)/k\rfloor`$ independent blocks of size $k$ and a remainder $`s\in[r_n,r_n+k)`$ served by (8). The symmetrized independent protocol has error at most $`1/3-s\gamma/n`$. Simulate this **whole** protocol in the hidden experiment. The allowance in (5) is covered. Thus both models satisfy

```math
\max(\rho_Q(n),\rho_P(n))
\le \frac{(n-s)\rho_Q(k)+s C_\eta}{n}. \qquad (10)
```

Taking the lower and upper limits and then the infimum over $k$ proves (7). In (9) and (10) the spare ladders affect the worst cost even if no errors occur. They never depend on the noisy records.

## Evaluation at the assigned crossover

Apply the independent row of the [score comparison](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/scale.md) at $`p=\eta^{1/10}/2`$. Its [lower bound (12)–(21)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/converse.md) uses the same one-report interval test, the information in the actual second list, independent first hint errors, and both exact parities after selection. Its [upper bound (6)–(11) and report](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md) uses one ladder per unit, hard caps and a fixed covering index. These apply to $Q$ with exactly the required floors. The comparison is with those author proofs. No single-ladder product posterior is assumed in $P$.

Set $`L=\log_3(1/\eta)`$ and let $`D_3`$ denote binary relative entropy to base three. Equations (7) and the independent bounds give

```math
\rho=\frac{a}{2}L+O(\log L),\qquad
aD_3\!\left(\tfrac12+\tfrac{7}{10a}\,\middle\Vert\,\tfrac34\right)=\tfrac12,
\qquad a\gt14/5. \qquad (11)
```

On this branch the left side of the score equation increases continuously from zero to infinity. Thus the requested iterated limit is $`a/2`$. The [rational bounds](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/experiments.md#prices) give

```math
4.1724557697\lt a/2\lt4.1724557698,\qquad
4.0996537743\lt C_{\rm visible}\lt4.0996537744. \qquad (12)
```

Here $`C_{\rm visible}`$ is the leading coefficient for the same pairs with labels available at selection. For that comparison, disclosing a uniform matching with the first replies suffices. The known-pair upper construction has a symmetric first list. Its whole-pair requests are subsets of ladders, and allowing all subsets costs at most $n$ menu bits in place of $`n/2`$. This still fits together with the individual block lists since $`n=o(m\sqrt\eta)`$ as slack tends to zero. Conditional on the matching, pairs are independent for the cap analysis, uniformly for each word. Its lower bound grants all true top parities early and can draw a matching and its flips for the original protocol. The matching never goes to the reader. Thus even this timing comparison does not rely on redesigning the first list after seeing the pairs.
