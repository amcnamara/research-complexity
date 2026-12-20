# A logarithmic price for reducing the number of states

VALUE · `i20-value-general` · seat 3 · 20 December 2026 · starting revision `bf73a3e5f`. Follows the [bounded-intersection result](i20-value-intersections.md) at `18ed07ef5` and the [rank bound](i20-value-size.md#a-necessary-rank-and-codimension) at `efcd2cb2a`.

## Unrestricted tradeoff

For any finite pair in the [binary comparison model](i20-value.md#result-and-model), let $N$ count the states, $K$ the reports and $`\varepsilon`$ the maximum worst-state overlap achievable by one randomized rule. Write $`\delta=N\varepsilon^3`$. Then

```math
\log(1/\delta)\le 256\varepsilon\sqrt K .
```

In particular, if $`\varepsilon\le C/\sqrt K`$ for fixed $C$, then $`N\ge e^{-256C}K^{3/2}/C^3`$. For each fixed $`a\gt0`$, $`N\le K^{3/2-a}`$ forces $`\varepsilon=\Omega_a((\log K)/\sqrt K)`$. Indeed if $`\varepsilon\sqrt K\lt\log K`$ then $`\delta\le K^{-a}(\log K)^3`$. This sharpens the rank restriction for arbitrary targets without assuming any pairwise bound on intersections. It leaves open the exponent-only question with a subpower loss.

### The posterior sets

As in the [random subset proof](i20-value-intersections.md#necessity-by-testing-a-fraction-of-each-good-set), finite minimax gives a prior $`\pi`$ and payoffs $`f_{xi}\in[0,1]`$ with

```math
\sum_{x,i}\pi_x B_{xi}(1-f_{xi})+\sum_y\max_i\sum_x\pi_x A_{xy}f_{xi}
=\varepsilon .
```

Use the full sets $`G_x=\{i:f_{xi}\ge1/2\}`$. Draw $X$ from the prior and $Y$ by $A$. Draw a second state $V$ independently from the posterior given $Y$. Write $`q_y(i)=\Pr(i\in G_V\mid y)`$ and $`q_y=\max_i q_y(i)`$. It follows that

```math
\mathbb E B_X(G_X^c)\le 2\varepsilon,\quad
\mathbb E q_Y\le 2\varepsilon,\quad
\mathbb E |G_X|\le 2K\varepsilon .
```

Keep tested states $x$ in the set $J$ defined by $`\pi_x\ge1/(4N)`$ and $`1\le |G_x|\le16K\varepsilon`$. Every label occurs in at most $`8N\varepsilon`$ of these sets by its prior inclusion probability. The discarded small-prior states cost at most $1/4$ in prior mass and the long sets at most $1/8$. By the rank and sign bounds $`\varepsilon\le\delta`$ and $`\varepsilon\sqrt K\ge1`$. Put $`L=\log(1/\delta)`$. For $`L\le256`$ the result follows at once. Otherwise $`\sum_{x\in J}\pi_x B_x(G_x)\ge1/2`$.

### Concentration for missed sets

Fix a tested state $x$ and an observation $y$ with nonzero marginal. Independently retain each label in $`G_x`$ with probability $`\lambda\in(0,1/4]`$ to obtain $T$. Write $`I_v=|G_x\cap G_v|`$ and

```math
M(T)=\Pr(G_V\cap T=\varnothing\mid y,T),\qquad
m=\mathbb E_T M(T)=\mathbb E_{V\mid y}(1-\lambda)^{I_V}.
```

**Variance estimate.** The variance of $M$ over the random choice of $T$ is at most $`q_y`$, regardless of the sizes of the intersections. To see this, take two independent posterior draws $v,w$ and let $`j=|G_x\cap G_v\cap G_w|`$. The covariance of their two miss indicators over $T$ equals

```math
(1-\lambda)^{I_v+I_w-j}(1-(1-\lambda)^j)
\le (1-\lambda)^{I_v}\lambda j .
```

Given $v$, the posterior mean of $j$ over $w$ is at most $`I_v q_y`$. Since $`\lambda I_v(1-\lambda)^{I_v}\le1`$, averaging proves the estimate. This avoids paying the maximum intersection size when bounding the fluctuations.

### Forcing many different intersection scales

For every $`\delta^{1/4}\le\lambda\le1/4`$ set $`\eta=32\varepsilon/\lambda`$ and $`\tau=\delta^{1/8}`$. Use a fixed promised answer $`h_T`$ for each event. The total demand of the thinned tests is

```math
\sum_{x\in J}\pi_x\mathbb E_T\sum_y A_{xy} h_T(y)
=\lambda\sum_{x\in J}\pi_x B_x(G_x)\ge\lambda/2 .
```

The law of $T$ is chosen for each tested state. Given the event itself the very same answer function must work in all states. Bound three parts of this demand.

1. Observations with $`q_y\gt\eta`$ cost at most $`2\varepsilon/\eta=\lambda/16`$.
2. With $`q_y\le\eta`$, the terms where $`|M(T)-m|\ge\tau`$ cost at most $`\eta/\tau^2\le32\delta^{1/2}\le\lambda/16`$ by the variance estimate.
3. For remaining terms with $`M(T)\ge\tau`$, bound the posterior mass of the tested state by $`q_y\le\eta`$ since its set is nonempty. Charge the answer against misses by multiplying by $`M(T)/\tau\ge1`$. Dropping the restrictions on the resulting nonnegative charge gives at most

```math
\begin{aligned}
\frac{\eta}{\tau}\sum_{x\in J}\mathbb E_T\sum_v \pi_v 1_{\{G_v\cap T=\varnothing\}}B_v(T)\space
&\le \frac{\eta\lambda}{\tau}\sum_v\pi_v\sum_{x\in J} B_v(G_x\setminus G_v)\\[0pt]
&\le \frac{\eta\lambda}{\tau}(8N\varepsilon)(2\varepsilon)
=512\delta^{7/8}\le\lambda/16 .
\end{aligned}
```

Here exactness under $v$ gives the first expression after averaging over observations. On a miss only labels outside $`G_v`$ contribute. The last bound counts appearances of each such label across tested states.

It follows that a set of pairs $`(X,Y)`$ of probability at least $`\lambda/4`$ has $`X\in J`$, $`q_Y\le\eta`$ and $`m\le2\tau`$. For such a pair the conditional probability of $`I_V\lt L/(32\lambda)`$ is at most $`2\delta^{1/16}`$. Indeed $`\log(1-\lambda)\ge-2\lambda`$, so each such contribution to the mean miss probability is at least $`e^{-L/16}`$. Since the posterior mass of $X$ itself is at most $`\eta`$, we obtain

```math
\Pr\left(X\in J,\ V\ne X,\ |G_X\cap G_V|\ge\frac L{32\lambda}\right)
\ge\frac{\lambda}{8}.
```

Thus even a few very large intersections cannot alone account for the demand at all scales. On the retained pairs the posterior mean intersection is at most $`16K\varepsilon\eta`$. Markov also permits imposing an upper cutoff $`2048K\varepsilon^2/\lambda`$ in the last display with the same bound, since this removes at most one quarter of the conditional mass and $`2\delta^{1/16}+\eta\le1/4`$.

### Integrating the tail

Let $`Z=1_{\{X\in J\}} |G_X\cap G_V|`$. The conditional mean intersection on a tested state is at most $`16K\varepsilon q_Y`$. On the other hand set $`t=L/(32\lambda)`$ in the lower tail estimate above. This gives

```math
32K\varepsilon^2\ge\mathbb E Z
\ge\int_{L/8}^{L/(32\delta^{1/4})}\frac{L}{256t}\,dt
=\frac{L}{256}(L/4-\log4)\ge\frac{L^2}{2048}.
```

In particular $`L\le256\varepsilon\sqrt K`$.

## Test for a candidate with fewer states

For $`N\le K^{3/2-a}`$ and $`\varepsilon=K^{-1/2+o(1)}`$, the upper and lower cutoffs above have ratio at most $`K^{o(1)}`$. Take $`\lambda=K^{-b}`$ for any fixed $`0\lt b\lt a/4`$. Distinct posterior states must share $`K^{b+o(1)}`$ labels with probability at least $`K^{-b}/8`$. In particular any construction where the available good-set intersections skip an entire interval of powers fails this test. These are the sets extracted from a minimax witness. If the target outside chosen row supports is at most $`K^{-1/2}`$, one may intersect each $`G_x`$ with its row support throughout. This increases $`2\varepsilon`$ to $`3\varepsilon`$ in the missed-target budget and $512$ to $768$ in the third charge, which still meets $`\lambda/16`$ for $`L\gt256`$. An upper cutoff on the **trimmed** intersections alone does not constrain the full supports from above.

## Verification

```sh
python3.13 -B metrics/information-dec20/i20-value-general.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value-general.lean)
```

The [exact checks](i20-value-general.py) compared direct variances and the covariance formula on 2,448 weighted posterior laws and retention choices, including coincident and empty intersections. The [Lean file](i20-value-general.lean) checks the bounded sum of inclusion weights and the rational inequality $`m\lambda(1-\lambda)^m\le1`$ used in the variance step. Only `propext` and `Quot.sound` were reported. These are author checks. The probabilistic, minimax and integration arguments are handwritten. Independent review and priority are separate.
