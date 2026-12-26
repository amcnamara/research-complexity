# A deficit bound in terms of simultaneous pivotal counts

Use the [full model](pairs.md) with $`P=\Theta(k^2)`$, **without a bound on pair incidence**. All logs are natural. Let $Q$ be any law on words making the fixed conjunction high, with relative entropy $D$ from the fair law. For a required position $h$ write

```math
r_h(x)=|\{i:x_i=1,\ h(x_{i\gets0})=0\}|,\qquad
a(L)=P^{-1}\mathbb E_Q\sum_{h: r_h(x)\le L}r_h(x).
```

A pivotal label can contribute once or twice. We always have $`0\le a(L)\le 2`$. For $`L\ge k`$ the truncated sum is the whole sum.

Set $`t_j=4^{-j}`$, $`K_j=kt_j`$, $`M_j=Pt_j`$ and $`R=P/k`$. Let $J$ be the largest integer with $`K_J\ge100\ln P`$. For large $k$ there is an absolute constant $C$ such that

```math
\boxed{
\sum_{j=0}^J a(k/\sqrt{K_j})^4
\le C D/R + o(1).
} \qquad (6)
```

In particular, suppose every word in a family making the conjunction high has at least $`\rho P`$ present labels pivotal at some requirement with $`r_h\le k/L`$, for a fixed $`\rho\gt0`$. Take $Q$ uniform on the family. If $`\sqrt{\ln P}\ll L\le\sqrt k`$ with $`L/\sqrt{\ln P}\to\infty`$, then

```math
\ln(2^P/|\text{family}|)\ge
\Omega_\rho\left(\frac Pk\ln\frac{L}{\sqrt{\ln P}}\right). \qquad (7)
```

Indeed all $j$ with $`100\ln P\le K_j\le L^2`$ contribute at least $`\rho^4`$. This gives order at least $`(P/k)\ln k`$ when $`L=k^\varepsilon`$ for any fixed $`0\lt\varepsilon\le 1/2`$. It gives the requested order for $`L=\exp(\sqrt{\ln k/\ln\ln k})`$. These are restrictions on the events at the **accepted words**, allowing completely overlapping supports. We never fix high-density patterns.

## Compare mean losses on one cube

Let $G$ count low required outputs. On every restricted cube of $m$ free bits it changes by at most two per bit. Write $`g(p)=\mathbb E_pG`$ for uniform bias $p$ on the free bits. Put $`I(p)=-g'(p)`$. It is the sum of expectations of the nonnegative individual insertion indicators of required positions, by differentiating the finite product. The full weight law implies $`I(p)\le 2m`$. Constant low requirements may be retained.

Suppose $`m\le2M`$, every output has arity at most $`2K`$ in the restriction and $`K\ge1`$. Write $`b=1/2`$ and $`d=1/(16\sqrt K)`$. Then

```math
g(b-d)\le g(b)+\sqrt{8Md\,g(b)}. \qquad (8)
```

To see this compare probabilities at biases $`b-u,b+u,b-3u`$, where $`0\le u\le d`$. For a single bit the ratio of the square of the first probability to the product of the other two is

```math
\frac{(b\pm u)^2}{(b\pm u)^2-4u^2}\le 1+32u^2 .
```

The denominator is at least $`(7/16)^2-4/256\gt1/8`$. Over an input pattern on at most $`2K`$ bits the ratio is at most $`\exp(64Ku^2)\lt2`$. Sum using Cauchy over patterns contributing to each derivative and over labelled occurrences. Consequently

```math
I(b-u)^2\le 2 I(b+u) I(b-3u)\le 8M I(b+u).
```

Integration and Cauchy give $`(g(b-d)-g(b))^2\le 8Md(g(b)-g(b+d))`$. This proves (8). It compares a downward change with the **available loss at the unbiased point**. It needs the derivative bound also at the farther downward bias.

## One chain of exposures

Choose nested live sets $`S_0\supseteq\cdots\supseteq S_J\supseteq S_{J+1}=\varnothing`$, independently of the word. Start with the full set and keep each live bit independently with probability $`1/4`$ at each transition through $J$. Put $`B_i=S_i\setminus S_{i+1}`$. For a fixed chain expose the blocks in increasing order of $i$. Write $`D_i`$ for the expected conditional relative entropy of block $`B_i`$ from its fair law given the earlier blocks, with all conditioning under $Q$. Thus $`\sum_i D_i=D`$. Define $`e_i=\mathbb E_{\rm chain}D_i`$.

For $`0\le j\le J`$, keep the bits outside $`S_j`$ distributed as under $Q$. Compare two completions on $`S_j`$.

* In the first keep the original $Q$ word.
* In the second generate independent fair bits.

One may also pass the completed bits of $`S_j`$ in either experiment through the same channel deleting ones independently with probability $`2d_j`$, where $`d_j=1/(16\sqrt{K_j})`$. Thus the second completion after the channel is independent at bias $`b-d_j`$.

With or without this channel, the absolute difference in expected losses after averaging the experiments over the chain is at most

```math
E_j=\sum_{i=j}^J\sqrt{2M_i e_i}. \qquad (9)
```

Indeed, for a fixed chain use hybrids with an initial segment of blocks drawn jointly from $Q$ and the rest fair. Between successive hybrids condition on the earlier blocks. As a function of block $`B_i`$ the expected loss, with later blocks fair and after any channel, changes by at most two per bit. Use common channel randomness to see this. The [bounded differences estimate (3)](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#loss-and-the-cost-of-conditioning) and concavity give a bound $`\sqrt{2|B_i| D_i}`$ after averaging over the prefix. Cauchy over chains and $`\mathbb E|B_i|\le M_i`$ prove (9).

Normalize by writing $`z_j=E_j/(M_jd_j)`$. Since $`M_i=4^{j-i}M_j`$ and $`M_j/K_j=R`$,

```math
z_j=16\sqrt{2/R}\sum_{i=j}^J 2^{j-i}\sqrt{e_i},
\qquad \sum_{j=0}^J z_j^2\le 2048 D/R. \qquad (10)
```

For the last step apply Cauchy with weights $`2^{j-i}`$ and sum both geometric series. The same entropy increments can now be used at all scales with a bounded total cost.

## Counting distinct losses

Before deletions the first completion has zero loss. Thus the unbiased second completion has expected loss at most $`E_j`$. For each chain satisfying $`|S_j|\le2M_j`$ and restricted support sizes at most $`2K_j`$ (count the original essential sets intersected with $`S_j`$), apply (8) conditional on the exposed bits. A bad chain at scale $j$ has probability at most $`(2P+1)\exp(-K_j/3)`$ by the binomial upper tail, since there are just $`2P`$ nonconstant positions. On every chain the loss is at most $`2P`$ as constant requirements are high. By (9) again and concavity of the square root, the expected loss in the first experiment **after** deletions is bounded by

```math
2E_j+\sqrt{8M_jd_j E_j}+2P(2P+1)\exp(-K_j/3). \qquad (11)
```

On the other hand the channel in the first experiment, after averaging over the chain, deletes ones independently with probability $`s=2t_jd_j`$. At $x$ a loss at $h$ occurs if **any** of its $`r_h(x)`$ pivotal present labels is deleted, by monotonicity. For $`r\le k/\sqrt{K_j}`$ we have $`sr\le1/8`$, so $`1-(1-s)^r\ge sr/2`$. Summing over $h$, the lower bound on this expected loss is

```math
M_jd_j\, a(k/\sqrt{K_j}).
```

Combine with (11) and divide by $`M_jd_j`$, which is at least one for large $k$. The result is at most $`2z_j+\sqrt{8z_j}+O(P^{-25})`$. For $`z_j\le1`$ this bounds the fourth power of the truncated count by $`O(z_j^2+P^{-100})`$. For $`z_j\gt1`$ use $`a\le2`$. Summing and applying (10) proves (6).

### The remaining possibility

For $`f_k=\sqrt{\ln k/\ln\ln k}`$ a putative family of pivotal words with $`D=o(R f_k)`$ must have $`a(k/\exp(f_k))=o(1)`$. On all but an $`o(1)`$ fraction of those words at least $`P/16`$ distinct pivotal labels must therefore break outputs having more than $`k/\exp(f_k)`$ simultaneous pivotal inputs each. At most $`2P\exp(f_k)/k`$ such positions can occur at one word. Their identities can vary with the word. At a tight central rank of [a sorted block](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/checks.md#disjoint-sorted-blocks), the pivotal count is about $`k/2`$. In that example (6) alone gives no logarithmic gain.

### Coverage

[Deletions.lean](Deletions.lean) verifies the three-bias pattern inequality used in (8), the squared norm bound for the matrix in (10) from its row and column sums, and the scalar lower bound on distinct losses. [deletions.py](deletions.py) uses [the same monotone truth tables](pairs.py) to check the slope, integrated loss and deletion bounds with integer arithmetic on 5,888 conjunctions and 11,500 high words counted with their maps and requirements. It tests the two conditional comparisons using a channel on one bit, with and without deletions, for every nonempty subfamily above a rank-two requirement on four bits. This gives 16,376 cases with floating-point tolerance $`10^{-10}`$. Run `python3 -B deletions.py` here. These checks do not formalize the full entropy proof.
