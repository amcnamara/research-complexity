# Exact slack after two shifted changes of equations

**PRIOR · compare · candidate.** In the [one-level construction](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#why-two-stages-suffice) a common sequence of forms has slack $R$. A short invertible change of equations then recovers ranks up to an additive loss with high probability. To make the output *another common sequence*, we need **exact** ranks away from a narrower interval and exponentially small error in its width. We prove that transition conditional on every admissible incoming sequence. The bound is sharp to first order already on one subspace.

## Statement

Work over the binary field. Fix a finite list of pairs $`W\subseteq U`$ in the row domain of an ordered sequence $C$ of $N$ linear forms, writing $`\rho=\dim W`$, $`\dim U=\rho+\delta`$ for each pair. For positive integer $R$ assume $`4R\mid N`$, $`N\ge\rho+R`$ and $`0\le\delta\le 2`$. Write $`G_R`$ for both of the following on **every** pair.

1. The first $`\max(0,\rho-R)`$ forms map $W$ onto all their coordinates.
2. The first $`\rho+R`$ forms are injective on $U$.

Use the same two stages as in [the nested projections](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#nested-projections-that-move-only-a-short-boundary). Independently on each consecutive block of $`4R`$ rows apply a uniform invertible change. Independently again mix on blocks **between the midpoints** of the first blocks, including both end pieces of length $`2R`$. Denote the combined action by $`P_R`$. It and its inverse have bandwidth at most $`8R`$.

**Slack lemma.** Fix any $C$ satisfying $`G_R`$. For $`1\le r\le R`$, on a single pair

```math
 \Pr[\text{either condition of }G_r\text{ fails on }P_RC]
 \le (1+2^\delta)\big((1+2^{-R})2^{-r}+2^{-R}\big).                 \qquad (1)
```

Sum over pairs for the simultaneous guarantee. There is no assumption on their relative positions. Moreover the same bound holds after any additional independent uniform invertible block stages on fixed partitions, with bandwidth then charged separately. The estimate concerns the fixed pairs, before any conditioning on later success.

## The two counts

On the first $t$ coordinates write $`d_W(t),d_U(t)`$ for the two restriction ranks. Count nonzero row relations on $W$ and nonzero vectors of $U$ killed by the rows, respectively,

```math
 D_t=2^{t-d_W(t)}-1,\qquad K_t=2^{\rho+\delta-d_U(t)}-1.
```

Mix just one stage, conditioning on the entire previous sequence. At $`a\le t\le b`$ in a block $`(a,b]`$, put $`\theta=(2^{t-a}-1)/(2^{b-a}-1)`$ and $`\phi=(2^{b-t}-1)/(2^{b-a}-1)`$. Invertibility preserves both counts at all block endpoints. Exact conditional means satisfy

```math
 \begin{aligned}
   \mathbb E D'_t &=D_a+\theta(D_b-D_a)\le D_a+2^{t-b}D_b,\\[0pt]
   \mathbb E K'_t &=K_b+\phi(K_a-K_b)\le K_b+2^{a-t}K_a .
 \end{aligned}                                                     \qquad (2)
```

For the first identity take a relation through $b$ and transport its coefficients by inverse transpose. Those supported through $a$ survive. Each remaining block coefficient vector is uniform among nonzero vectors and must be supported on the first $`t-a`$ entries of the block. For the second, a vector killed up to $a$ but not $b$ has a nonzero value vector in the block. Its uniform nonzero image must be supported on the last $`b-t`$ entries. Transitivity gives both uniformities. Expectation here only sums indicators. Dependencies among the witnesses cause no change.

Use increasing signed coordinate $x$ in each of the following two directions.

| Count $X$ | $x$ | $e$ |
| --- | --- | --- |
| $`D_t`$ | $`t-\rho`$ | $0$ |
| $`K_t`$ | $`\rho-t`$ | $`\delta`$ |

The exact mean in (2) interpolates the counts **linearly in** $`2^x`$. In the second line start at $b$ and travel toward $a$.

## First midpoints and second cuts

Before mixing, $`G_R`$ implies two bounds everywhere,

```math
            X(x)\le 2^{e+x+R},\qquad X(x)\le 2^{e+\max(x,R)}.             \qquad (3)
```

Indeed both restriction ranks are at least $`\min(t,\rho-R)`$. Reading backwards from injection, a row can add at most one rank, so the two ranks are also at least $`\min(t-R,\rho)`$ and $`\min(t-R+\delta,\rho+\delta)`$, respectively. Use the zero count when a claimed exponent is negative. For example, $`K_t=0`$ once $`t\ge\rho+R`$.

At a first midpoint the block endpoints are $`x-2R,x+2R`$ in the chosen direction. Bound the nearer term in (2) with the first inequality of (3), the discounted term with the second. This gives

```math
 \begin{aligned}
 \mathbb E X'(x)&\le 2^{e+x-R}
        +2^{-2R}2^{e+\max(x+2R,R)}\\[0pt]
 &=2^{e+x-R}+2^{e+\max(x,-R)}\\[0pt]
 &\le 2^e\big((1+2^{-R})2^x+2^{-R}\big)=F_e(x).
 \end{aligned}                                                       \qquad (4)
```

At the two exterior endpoints the count is at most $`2^{e+x}`$ directly. Thus (4) holds at every endpoint of stage two. Condition on stage one, use the **equalities** in (2), then average. The weights are fixed by the cuts. Since $`F_e`$ is affine in $`2^x`$, the interpolated endpoint bounds give exactly $`F_e(x)`$ everywhere. This also proves the assertion about further stages by induction. In particular there is no repeated factor of two.

At each requested cut $`x=-r`$, failure requires count at least one. Omit the automatic onto test if $`\rho\le r`$. Summing the two expectations proves (1). No independence between the two rank tests, between prefixes, or between midpoints of adjacent intervals enters the proof.

## An adverse incoming sequence

Take $`W=U`$, $`\rho=4R`$, $`N=8R`$. The rank increments in order are $`3R`$ ones, $R$ zeros, $R$ ones and $`3R`$ zeros. Use successive distinct basis forms for the ones. This satisfies $`G_R`$. With any number of changes on just the **unshifted** partition the middle cut has rank $`3R`$. Onto at $`4R-r`$ is impossible for $`r\lt R`$. Even a subsequent change of forward bandwidth $`8r`$ cannot help when $`8r\lt R`$, since only the first $`4R-r+8r`$ old rows are available there.

For both stages put $`A(k,l)=\prod_{j=0}^{k-1}(1-2^{j-l})`$, the probability that $k$ independent uniform rows of length $l$ are linearly independent, by successive exposure. A block of length $l$ with rank increment $k$ has the law of $l$ uniform rows of length $k$ conditioned on spanning, after quotienting out earlier rows and choosing a basis. Indeed invertible left multiplication is transitive on full column rank matrices.

At $`2R`$ the first block must have independent rows and at $`6R`$ the second must have completed the rank. These are necessary for the two final cuts by unit rank growth and monotonicity. Their probabilities are equal. For the first, complete the span in the last $`2R`$ rows modulo the first $`2R`$, and for the second require its entire increment of $R$ in the first half. The probabilities are

```math
 \frac{A(2R,3R)A(R,2R)}{A(3R,4R)}
             =\frac{A(R,2R)}{A(R,4R)} .
```

The blocks are independent. Given both events, the central second-stage block has increment $`2R`$. It needs its first $`2R-r`$ rows independent, then its next $`2r`$ rows to span the remaining quotient of dimension $r$. Thus the exact joint success probability is

```math
  \left(\frac{A(R,2R)}{A(R,4R)}\right)^2
       \frac{A(2R-r,2R)A(r,2r)}{A(2R,4R)} .                         \qquad (5)
```

Using $`A(k,l)=1-2^{k-l}+2^{-l}+O(2^{2(k-l)})`$ by the first two inclusion-exclusion bounds, failure is

```math
                 2(2^{-r}+2^{-R})+O(2^{-2r})
```

uniformly as $`r\to\infty`$, $`r\le R`$. This matches (1) through first order for $`\delta=0`$. Even perfect conditioning on an incoming sequence satisfying the prescribed slack cannot in general give error exponentially smaller in $r$. At equal scales the two inherited terms matter. With $`R-r\to\infty`$ the leading coefficient is the fresh-row one. This example tests the conditional rank guarantee. It does not force a wrong answer by a version whose center failed the guarantee.

## Checks

[Slacks.lean](Slacks.lean) proves the interpolation fraction estimate, (3) from the displayed rank bounds, the midpoint and exterior inequalities, and exact preservation of the affine envelope between cuts. The uniform action, rank premises, expectation identity, probability conclusion and sharpness calculation are mathematical arguments above.

[profiles.py](profiles.py) computes exact joint laws by integer counts and rational weights. In a block with increments $`w\le u`$, the quotient for $U$ maps onto that for $W$. If ranks so far inside the block are $`i,j`$ on the two spaces, the next row has respectively $`2^j`$, $`2^{u-w+i}-2^j`$, $`2^u-2^{u-w+i}`$ choices for no increase, increasing only the larger space, or increasing both. Count lists ending at the required ranks. Thus one run checks both cuts on the same random sequence. The test uses all admissible ranks at the unshifted endpoints for two blocks, with the first and last shifted pieces included. The formula (5) is checked against this enumeration.
