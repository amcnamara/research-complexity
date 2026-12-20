# Product supports cannot compress the state exponent

VALUE · `i20-value-general` · seat 3 · 20 December 2026 · [posterior miss method](i20-value-general.md), revision `7f34f7a3f`. This is an obstruction for structured targets. The sensor, rule and set of allowed states are unrestricted.

## Statement

Use the [finite event comparison model](i20-value.md#result-and-model). The $K$ reports are tuples with coordinate alphabets of sizes $`h_j`$, so $`K=\prod_j h_j`$. Each state $x$ specifies a box $`S_x=\prod_j S_{xj}`$. Factor sizes $`s_j=|S_{xj}|`$ are fixed across states, and $`s=\prod_j s_j=K^{1/2+o(1)}`$. Assume every target row is within $`K^{-1/2+o(1)}`$ TV of uniform on its box. No product law on the states is assumed. Neither coordinate independence nor exact uniformity of the perturbed rows is needed.

For each factor $j$, let $`c_j`$ be the maximum of one and the sizes of intersections of two **unequal** factor sets occurring there. Suppose $`\prod_j c_j=K^{o(1)}`$. Equal factors may repeat without restriction.

**Theorem.** Achieving optimal reusable overlap $`\varepsilon=K^{-1/2+o(1)}`$ requires at least $`N=K^{3/2-o(1)}`$ states. More precisely, no subsequence can have $`N\le K^{3/2-a}`$ for a fixed $`a\gt0`$. If the number of nonsingleton factor supports is of order $`\log K`$, this last impossibility holds without the intersection assumption.

For example, the first conclusion covers growing products in which distinct local supports meet in at most one label. The full boxes can have polynomially large intersections by agreement in many factors. The [earlier small-intersection theorem](i20-value-intersections.md) did not handle such agreements.

## A common test for both regimes

Suppose toward contradiction that $`N\le K^{3/2-a}`$ along a sequence. Take the [minimax prior and payoffs](i20-value-general.md#the-posterior-sets), and write $`G_x=S_x\cap\{i:f_{xi}\ge1/2\}`$. For state $X$ under that prior and observation $Y$, let $`V,W`$ be conditionally independent posterior states given $Y$, independent of $X$ given $Y$. Put $`q_y=\max_i\Pr(i\in G_V\mid y)`$. By the payoff budget and the TV assumption,

```math
\mathbb E q_Y\le2\varepsilon,\qquad
\mathbb E B_X(G_X^c)\le K^{-1/2+o(1)},\qquad
\mathbb E |S_X\setminus G_X|\le K^{o(1)} .
```

The last estimate compares the mass of the omitted labels to their uniform mass in the box.

Fix $`0\lt b\lt\min(a/4,1/100)`$. Keep states $x$ in $J$ with $`\pi_x\ge1/(4N)`$ and $`|S_x\setminus G_x|\le K^{2b}`$. Their prior mass is at least $`3/4-o(1)`$. Each $`G_x`$ is nonempty there.

For $`x\in J`$ take any random test $`T\subseteq G_x`$ independent of the sensor, retaining each member with probability $`\lambda=K^{-b+o(1)}`$, without assuming independent retentions. The exact answers $`h_T(y)`$ have demand

```math
\sum_{x\in J}\pi_x\mathbb E_T B_x(T)
=\lambda\sum_{x\in J}\pi_x B_x(G_x)\ge\lambda/2.
```

As in the [miss charge](i20-value-general.md#forcing-many-different-intersection-scales), discard observations with $`q_y\gt\eta=32\varepsilon/\lambda`$, losing at most $`\lambda/16`$. On the rest, for each tested state its posterior mass is at most $`\eta`$. Terms with posterior miss probability $`\Pr(G_V\cap T=\varnothing\mid y,T)\ge1/8`$ contribute at most

```math
8\eta\lambda\sum_v\pi_v\sum_{x\in J} B_v(G_x\setminus G_v)
\le 8\eta\lambda(8N\varepsilon)K^{-1/2+o(1)}
\le K^{-a+o(1)}=o(\lambda).
```

Indeed on a miss the answer can be charged to labels outside $`G_v`$ using exactness in state $v$, and a label belongs to at most $`8N\varepsilon`$ tested sets. Consequently the following event has probability at least $`\lambda/4`$ under $`X,Y,T`$, giving untested states the empty test.

```math
X\in J,\qquad q_Y\le\eta,\qquad
\Pr(G_V\cap T\ne\varnothing\mid Y,T)\gt7/8 . \qquad (1)
```

Here and below the conditional probability means a fresh posterior draw given the observation alone, scored on the specified test. The draw is independent of the tested state and its test conditional on $Y$.

## Few factors on the logarithmic scale

Let $d$ count coordinates with $`s_j\ge2`$. First suppose $`d=o(\log K)`$. For fixed $x$ retain labels in each $`S_{xj}`$ independently with probability $`s_j^{-2b}`$, independently across coordinates. Take the product of these random sets and intersect with $`G_x`$. Then $`\lambda=s^{-2b}`$.

By (1) there is probability at least $`(7/8)^2\lambda/4`$ that $`X\in J`$, $`q_Y\le\eta`$ and **both** $`G_V,G_W`$ hit this test. We show it is $`o(\lambda)`$. Restrict to the first two conditions. Discard draws with more than $`K^{2b}`$ omitted labels in either posterior state. Their probability before restriction is $`K^{-2b+o(1)}`$ by the posterior marginal law. Also discard draws with $`|S_X\cap G_V|\gt K^{3b}`$ or the same for $W$. Conditional on the tested state and observation the expected size is at most $`s\eta=K^{b+o(1)}`$, so this costs at most $`K^{-2b+o(1)}`$ more. For remaining draws,

```math
|S_X\cap S_V|,\ |S_X\cap S_W|\le K^{4b}.
```

**Shared coordinates of two hits.** Write $`s_D=\prod_{j\in D}s_j`$ for any subset of nonsingleton coordinates. Given $`X,Y,V`$ with $`|S_X\cap G_V|\le K^{3b}`$, the chance that some tuple from $`S_X\cap G_W`$ agrees on $D$ with one from $`S_X\cap G_V`$ is at most $`K^{3b}(s/s_D)\eta`$. There are at most $`K^{3b}`$ first tuples and at most $`s/s_D`$ completions inside $`S_X`$ of each projection, each in $`G_W`$ with probability at most $`\eta`$. Thus for $`s_D\gt K^{6b}`$ this probability is at most $`K^{-2b+o(1)}`$. Union over $`2^d=K^{o(1)}`$ possibilities. Off another exceptional set of probability $`o(\lambda)`$, **every** pair of possible hitting tuples shares coordinates of total size product at most $`K^{6b}`$.

**Cost of retaining the hits.** If either full box intersection is empty there is no double hit. Otherwise, coordinates where $`S_{Xj}=S_{Vj}`$ have size product at most $`K^{4b}`$ by the full intersection bound. The same holds for $W$. Ignore retention in their union, of size product at most $`K^{8b}`$. In the remaining coordinates there are at most $`(\prod_j c_j)^2=K^{o(1)}`$ projected tuple pairs to test. Keep only pairs admitting completions in $`S_X\cap G_V`$ and $`S_X\cap G_W`$ respectively. Each projected pair survives with probability at most

```math
\lambda^2 (K^{8b})^{4b}(K^{6b})^{2b}
=\lambda^2 K^{44b^2}.
```

The first multiplier drops both retention tests on ignored coordinates. The second refunds one retention for each shared label in the remaining coordinates. Since $`44b^2\lt b`$, even the union over projected pairs costs $`o(\lambda)`$, contradicting (1).

## Many bounded factors

Otherwise pass to a subsequence with $`d\ge c\log K`$ for some constant $`c\gt0`$. Since $`\sum_j\log h_j=\log K`$, at least half of these coordinates have bounded alphabet size. Select $`m=\Omega(\log K)`$ coordinates with identical sizes $`h_j=h`$, $`s_j=u\ge2`$ by pigeonholing.

First, $`h\ge u^2`$ is necessary. Apply the [sign rule](i20-value.md#universal-lower-estimate) on the complementary alphabet of size $`K/h^m`$, possible by pulling back events of the marginal. Append independent uniform answers on the $m$ selected coordinates. For an exactly uniform box target, the resulting pointwise lower estimate on that box is the target times $`(h^m/K)^{1/2}(u/h)^m`$. For the actual target, the same decoder dominates its complementary marginal times $`(h^m/K)^{1/2}`$ tensored with independent uniform selected coordinates. Replacing this marginal by the uniform-box marginal changes its scaled law in half absolute sum by at most the target TV tolerance. Replacing the target itself costs at most that tolerance again. Therefore the overlap is at least

```math
K^{-1/2}(u/\sqrt h)^m-2K^{-1/2+o(1)} .
```

This contradicts the assumed exponent when $`h\lt u^2`$.

Choose $b$ small enough also to ensure $`k=\lfloor b\log K/\log u\rfloor\le m/64`$. There is a family of $`K^{\Omega(1)}`$ subsets $C$ of size $k$ among the selected positions, any two sharing at most $`k/2`$ indices. Indeed a random size-$k$ subset contains a specified $`\lceil k/2\rceil`$-subset with probability at most $`(k/m)^{\lceil k/2\rceil}`$. Union over at most $`2^k`$ choices in a fixed previous set gives at most $`4^{-k}`$, allowing greedy selection.

For each $C$ pin the coordinates there to one uniformly drawn tuple from the corresponding projection of $`S_X`$ and intersect the cylinder with $`G_X`$. This retains each label with probability $`\lambda=u^{-k}`$. For each $C$, (1) implies a set of observations of probability at least $`\lambda/4`$ with $`q_y\le\eta`$ on which some fixed tuple on $C$ belongs to the projection of $`S_V`$ with posterior probability at least $`7/8`$. The tuple may depend on $y$. Exclude observations where the posterior chance of more than $`K^{2b}`$ omissions exceeds $1/8$. This costs at most $`K^{-2b+o(1)}=o(\lambda)`$, leaving a set $`E_C`$ of probability at least $`\lambda/8`$.

On $`E_C`$, at least half of the posterior states contain the specified tuple in projection and have at most $`K^{2b}`$ omissions. If an observation belonged to both $`E_C`$ and $`E_{C'}`$, the same holds for a single tuple on the union. Indeed both pins occur simultaneously in the two projections with probability at least $`3/4`$. Product structure allows taking the first tuple on $C$ and the second on $`C'\setminus C`$ even when the two choices disagree on common coordinates.

For either pinned set of positions of size $`l\le2k`$, each such state has at least $`s/u^l-K^{2b}\ge s/(2u^l)`$ remaining good labels extending the pin. Averaging over the $`K/h^l`$ possible extensions gives

```math
q_y\ge\frac{s}{4K}(h/u)^l\ge\frac{s}{4K}u^l.
```

For a union $`l\ge3k/2`$, this exceeds $`\eta=K^{-1/2+b+o(1)}`$. Thus the sets $`E_C`$ are disjoint. Individually each contributes at least $`(\lambda/8)(s/(4K))u^k=s/(32K)`$ to $`\mathbb E q_Y`$. The polynomially many contributions contradict $`\mathbb E q_Y\le2\varepsilon`$. This finishes the second regime and the proof.

## Boundary

These two tests use different features. The number of projections matters in the first argument. The second needs many small factors and no control on distinct intersections. Neither proof requires the sensor to generate a list or the states to range over the full product. The remaining candidates include nonproduct families whose intersections are distributed over many scales and cannot be captured by a small number of coordinate agreements.

## Verification

```sh
python3.13 -B metrics/information-dec20/i20-value-boxes.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value-boxes.lean)
```

The [exact controls](i20-value-boxes.py) enumerate 6,561 projected double-hit laws and 1,296 pin pairs including 648 disagreements, with one arbitrary deletion in each box. [Lean 4.19.0](i20-value-boxes.lean) checks compatibility of joined pins, the finite count bound for extensions, and retention accounting in integer logarithmic units. The latter two use `propext` and `Quot.sound`, and pin joining uses no axioms. These author checks leave the minimax, posterior probability and asymptotic arguments handwritten. Full independent review and priority are separate.
