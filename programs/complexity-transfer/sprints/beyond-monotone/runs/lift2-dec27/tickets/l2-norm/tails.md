# How small a tail suffices, and a limit of the method

Use the notation and hypotheses of [the rounding proof](rounding.md). For $`0\lt t\le1`$ let

```math
U(t)=\max_i\sum_{a:\,u_i(a)\lt t}u_i(a).
```

The following bound allows discarded coefficients on **every** wire, with no dependence on the number of times it is used.

```math
U(t)\le\frac{1}{2560M^2}
\quad\Longrightarrow\quad
p\le4096(P+2s+2)\, M^5 t^{-2}e^{-\gamma v}. \qquad (5)
```

In particular take $`t=e^{-\gamma v/4}`$ to retain a linear exponent. The premise controls the absolute mass of a tail. The mere fact that the squared mass of that tail is at most $`At`$ does not supply this premise.

For each measure $`\lambda`$ retain contributions of coefficients of size at least $t$ and convolution terms using **two** such coefficients. The discarded nonnegative measure has mass at most $`5U(t)`$ by summing the three possible single terms and using $`2AU(t)/M`$ for the convolution. In (1) of the rounding proof, terms using a discarded contribution on either side sum to at most $`10U(t)\le\epsilon/2`$ because the denominator is the full coset mass. Every remaining pair lives in a coset of mass at least $`t^2/M`$. By (4) their expected normalized sum is at most $`16M^3t^{-2}e^{-\gamma v}`$. Apply Markov's inequality at $`\epsilon/2`$ and sum over physical measures.

A more local sufficient premise is that for each measure and all but a fraction $`\delta`$ of masks, the total weight in cosets of mass below $w$ is at most $`\epsilon/2`$. Then

```math
p\le(P+2s+2)\left(\delta+4096M^4 w^{-1}e^{-\gamma v}\right).
```

Indeed, those cosets contribute at most their weight in (1), and elsewhere divide (4) by $w$. This form can group many small coefficients together. The exceptional masks can be different for every measure.

## A bound before the endpoint

For any fixed $`0\lt q\lt1`$, put

```math
H_q=\max_i\sum_a u_i(a)^q.
```

The constant-one output gives $`H_q\ge1`$. Since $`U(t)\le t^{1-q}H_q`$, take $`t=(2560M^2 H_q)^{-1/(1-q)}`$. Thus **unconditionally**

```math
p\le4096(P+2s+2)M^5
(2560M^2 H_q)^{2/(1-q)} e^{-\gamma v}. \qquad (6)
```

One has $`M\le H_q+1`$. This is polynomial in $`P+s+1`$ and $`H_q+1`$ at any fixed $`q\lt1`$. The dependence deteriorates at one. A test with $`\log(P+s+1)=o(v)`$ and $`\log(1/p)=o(v)`$ must have exponential $`H_q`$ for every such fixed $q$, even if the wire attaining it varies with $q$.

## A genuine obstruction to removing the denominator

Use any graph in the assignment. Choose a vertex $z$. Form the AND $F$ of the all-zero tuple ports at **all vertices except** $z$. Every edge is observed at least once. On rows this is exactly $`[x=0]`$. All intermediate ANDs are indicators of subspaces and have spectral norm one. The coefficients of $F$ are identically $`2^{-m}`$.

Make this wire affect the test on the actual law. At each vertex compute by OR the two existence bits for full-star parity zero and one. Combine them by the two-state parity recurrence, OR of the two possible ANDs for each right side. Take the even answer $G$ and output $`G\lor F`$. Each row has even total, so the output is identically one there. The size is $`O(P+v)`$ and the maximum spectral norm is bounded in terms of $`\Delta`$. Initial ORs are on one star, completed parity states on rows are parity indicators, and the intermediate products cost at most the product of the norms. Both computation and evidence refer to physical gates, including the last OR.

On a column with $`D=E`$, $G$ rejects every odd demand and $F$ accepts precisely the one with the only one at $z$. This mask has positive probability, for instance when no vertex is marked. For $`D\ne E`$, an endpoint of a missing edge has both full-star parities available. All other tables are nonempty, so $G$ accepts. The actual rejection mass is

```math
\Pr[D=E](1-2^{1-v})\le e^{-\tau m}.
```

This example **does not refute the proposed first moment inequality**. It rules out deducing the small-loss premise of the rounding proof even for a wire necessary to the answer of this particular test on some sampled columns.

Indeed the wire measure is uniform with mass $`1+1/M`$ since convolving the uniform probability with itself leaves it unchanged. There are $`2^{m-v+1}`$ cosets, each uniform internally. In each coset a uniform difference from **any** center is the cut of a uniform vertex subset. If $`Z\sim\mathrm{Bin}(v,1/2)`$ then

```math
R_D(\lambda_F)=(1+1/M)\Pr[v/6\le Z\le5v/6].
```

This also equals the least possible total weight outside the good balls, for every sampled $D$. The displayed probability tends to one, for example by the variance bound $`\Pr[|Z-v/2|\ge v/3]\le9/(4v)`$. The unnormalized pair sum is smaller than (1) by the factor $`(1+1/M)2^{-(m-v+1)}`$ obtained from the common coset mass. This gap is exponential here. For instance, take a spanning tree and delete a tree edge so that one side has size between $`(v-1)/\Delta`$ and $`v/2`$ by taking a largest branch at a centroid. A centroid exists by moving into an oversized branch until none remains, strictly decreasing the largest component size at each such move. Expansion forces at least $`\alpha(v-1)/\Delta-1`$ edges off the tree.

The obstruction is specific to measuring all the weight outside one ball in each coset. An affine indicator can admit other ways of using its many coefficients.

## Why the conditioning test matters

Fix a proper set $S$ of $k$ vertices, $`k\le v/4`$, and use the full support. The AND of the local full-parity zero bits on $S$ is a legal row function with Fourier norm one. The equations are independent since no nonempty subset of $S$ has zero cut. Approximating the indicator by zero has uniform-row squared error $`2^{-k}`$, but conditional squared error **one** under the local equations with zero demands. The odd demand law gives this pattern probability $`2^{-k}`$. Averaging over that pattern alone is an essential part of any argument using its rarity. More generally, conditioning on $k$ independent equations increases a nonnegative expectation by at most $`2^k`$, with equality on this example. The formulas (2) and (5) avoid conditioning on a favorable demand. They bound the failure event over masks and then apply simultaneously to every odd demand.
