# From full conditional discrepancies to mixture size by random reveal

Coordinator derivation, 20 December 2026 UTC. This is a separate test for the [third sprint priority](https://github.com/amcnamara/research-complexity/blob/2c9d8f1c1e20f6acb5d8d0965ce2af1fc79aa38e/PROGRAM.md#priorities-for-the-remaining-sprint). It works at every fixed interaction order and allows changing signs. It pays for influences in **both** laws. The [fixed-sign proof](i20-depend-orientation.md) allows unrestricted pairwise competitors. The [mean interaction tests](i20-depend-mean.md) also use a different budget. Independent verification and priority remain open. No class obligation changes.

## A finite inequality

Let $`P,Q`$ be strictly positive laws on the same product of $r$ finite blocks. Write $`P_i(x)`$ for the distribution of block $i$ given all the others at $x$, and likewise for $Q$. Put

```math
\begin{aligned}
g_i(x)&=\mathrm{TV}(P_i(x),Q_i(x)),\\[0pt]
c_{ij}(P)&=\max_{x,y\text{ differing only at }j}\mathrm{TV}(P_i(x),P_i(y)),\\[0pt]
w_i&=\sum_{j\ne i}(c_{ij}(P)+c_{ij}(Q)),\\[0pt]
S_Q(x)&=\frac16\sum_i g_i(x)^2\min\{1,g_i(x)/w_i\}.
\end{aligned}
```

Take the minimum factor to be one at $`w_i=0`$. Then

```math
\sum_x \sqrt{P(x)Q(x)}\exp(S_Q(x))\le 1. \qquad (1)
```

The row sums need not be below one. Large values reduce the contribution of that block. The full conditionals can use future data unavailable to a sequential test.

### Proof

Fix a reveal order. At the step for $i$, let $`d_i(x)`$ be the TV gap between the two next-block predictions given just the revealed prefix of $x$. The affinity $a$ of these two predictions satisfies $`a^2+d_i^2\le1`$ by Cauchy–Schwarz applied to the sum and difference of their square roots. Thus $`a\le1-d_i^2/2`$. Multiply the geometric mean of the two transition probabilities by $`\exp(d_i^2/2)`$. The resulting weights sum to at most one at each prefix. Multiplying down the tree and summing the leaves gives

```math
\sum_x\sqrt{P(x)Q(x)}\exp\left(\frac12\sum_i d_i(x)^2\right)\le 1.
```

Now fix the entire word $x$. Each prefix prediction is a mixture of full conditionals over completions. Moving one completion to $x$ changes the conditional by at most the sum of the influences of the sites changed. Convexity and the triangle inequality give

```math
d_i(x)\ge\left(g_i(x)-\sum_{j\text{ after }i}(c_{ij}(P)+c_{ij}(Q))\right)_+ .
```

Reveal in increasing order of independent uniform marks on the unit interval. Given mark $`1-u`$ at $i$, the expected sum subtracted is $`uw_i`$. Jensen for the squared positive part gives, writing $`g=g_i(x)`$,

```math
\mathbb E d_i(x)^2\ge\int_0^1(g-uw_i)_+^2\,du
\ge\frac{g^2}{3}\min\{1,g/w_i\}.
```

For $`w_i\le g`$ bound the integrand below by $`g^2(1-u)^2`$. Otherwise integrate up to $`g/w_i`$. Average the tree inequality over orders and apply Jensen to the exponential separately at each word. This proves (1).

## Consequence for approximating a joint distribution

Suppose $`Q=\sum_{j=1}^M a_j Q_j`$ is a probability mixture. On a common event $G$ of target probability at least $`1-\eta`$, assume $`S_{Q_j}(x)\ge t`$ for each component. Then

```math
1-\mathrm{TV}(P,Q)\le\eta+\exp(-t)\sum_j\sqrt{a_j}\le\eta+\sqrt M\exp(-t). \qquad (2)
```

Indeed, off $G$ bound the overlap by the target mass. On $G$ bound it by the affinity, split the square root by subadditivity and apply (1) to each component. A different exceptional set for each rival requires controlling their union or another argument. At TV error at most $`\epsilon\lt1-\eta`$ this forces $`M\ge(1-\epsilon-\eta)^2\exp(2t)`$.

### Arbitrary fixed order and a budget shared across blocks

Take disjoint blocks of $k$ bits with $`k\ge2`$. Each competing component has log density equal to a sum of functions of at most $`k-1`$ visible bits each. The functions may span blocks. On $G$ suppose at least $`\beta r`$ target block conditionals have atom floor $s$ and

```math
\left|\sum_{z\in\{0,1\}^k}(-1)^{|z|}\log P_i(x)(z)\right|\ge D\gt 0 .
```

For these blocks the competitor's alternating sum vanishes by cancellation over an omitted bit in every term. Thus $`g_i\ge b=s\min\{1/2,D/4\}`$. Indeed if $`g_i\lt s/2`$ then both atom floors are at least $`s/2`$, so the log difference summed in absolute value is at most $`4g_i/s`$.

Assume for each component the combined row sums total at most $`Wr`$ with $`W\gt0`$. At most $`\beta r/2`$ rows exceed $`2W/\beta`$. Hence one may take

```math
t=\frac{\beta r b^2}{12}\min\{1,b\beta/(2W)\}.
```

This yields exponential component cost for fixed positive parameters and fixed error below $`1-\eta`$. Locations and signs can vary with the exterior. A dense graph is allowed if its influences fit the budget. Unrestricted dense components can exceed it.

**Example.** Split an even number of blocks into pairs. On each pair use density relative to uniform $`1+\rho\chi(z)\chi(z')`$ where $`\chi(z)=(-1)^{|z|}`$ and $`0\lt\rho\lt1`$. Take pairs independently. The conditional sign flips with the partner. The floor is $`(1-\rho)/2^k`$, the absolute contrast is $`2^{k-1}\log((1+\rho)/(1-\rho))`$ and the target row sum is $`\rho`$. This gives (2) with no exceptional mass against the stated bounded-influence competitors.

**Failure test.** On $r$ single bits take density $`1+\rho(-1)^{|x|}`$ relative to uniform and compare to uniform. Every full conditional gap is $`\rho/2`$ yet the entire TV distance is also $`\rho/2`$. Here $`w_i=(r-1)\rho`$. The score stays bounded. Counting the same parity discrepancy once per site without accounting for dependence would give a false exponential separation.

## Verification

[Lean](i20-reveal.lean) checks the conditional averaging inequality for finite unread-set laws and the scalar exponential charge from an affinity upper bound. The tree, influence comparison, integration and mixture argument are handwritten. [Exact tests](i20-reveal.py) check all words and orders of 20 pairs of binary laws on two to five sites, including the failure test. They check the reveal comparison and averaged score, leaving (1) to the proof. The classical [filtered Hellinger process literature](https://link.springer.com/content/pdf/10.1007/BF00366270.pdf) motivates the prefix comparison. The step to scrutinize here is averaging over orders to price full conditionals.

```sh
python3.13 -B metrics/information-dec20/i20-reveal.py
file="$PWD/metrics/information-dec20/i20-reveal.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Use a built Mathlib v4.19.0 project for `MATHLIB`. Both declarations report only standard axioms.
