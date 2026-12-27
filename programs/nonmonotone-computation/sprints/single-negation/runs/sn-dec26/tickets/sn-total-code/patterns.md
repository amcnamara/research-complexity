# What every cheap total encoding must distinguish

Here is an obstruction that **quantifies over all codes**, including all choices of auxiliary positive functions and both independent branches. It bounds how much of a common set of inputs can be handled by fixing the difficult ports of any one code. A separate construction attains a small total code on precisely the same family. It uses many different ports with large certificates. This is a size tradeoff, compatible with a universal polynomial representation.

## The simultaneous test

Use the [total code model](statement.md). Let $h$ be an increasing bit on $n$ inputs with minimum positive size $`S_0(h)\gt0`$. In some input coordinates of another increasing bit $g$ suppose we can set constants so the rest are $n$ independent $u$ by $v$ arrays, with $`u,v\ge32`$, and

```math
g(y)=h(D_1(y),\ldots,D_n(y)),\qquad
D_i=\text{OR of the row ANDs in array }i.
```

Write $`L=uv`$. For a total code $`g=F(E)`$ of price at most $t$ (ports plus gates), after the restriction choose **any** collection of ports to retain as variables for the comparison. A retained port must have zero certificate size at most $`u/16`$ and one certificate size at most $`v/16`$ on the restricted cube. A certificate is an assignment of raw coordinates forcing the port's value, with the bound required at every input giving that value. We may use bounds before restriction since they cannot increase. No such requirement applies to the other ports. Write $`E=(W,Z)`$ in this order. A pattern $p$ is a constant setting of the remaining ports $Z$. All inequalities between words are coordinatewise.

There exist a nonempty set $X$ of true words of $g$ and a nonempty set $Y$ of false words of $g$ on this restriction such that **simultaneously** for every code of this price, every allowed choice of retained ports and every pattern,

```math
\begin{aligned}
\Pr_{x\in X}[p\le Z(x),\ F(W(x),p)=1]&\le\epsilon,\\[0pt]
\Pr_{y\in Y}[Z(y)\le p,\ F(W(y),p)=0]&\le\epsilon,\\[0pt]
\epsilon&=\frac{16(t+1)(1+n\ln(2L))}{S_0(h)} .
\end{aligned}
\qquad (7)
```

Use uniform measures. The two sets can depend on the price and the chosen rectangle but precede the design of any encoder or circuit. The exceptional inputs within these sets can depend on every choice made afterward. For $`\epsilon\ge1`$ the assertion is trivial. The hypothesis on $`S_0`$ excludes projections and constants.

## Proof

For the true side form the signals

```math
J_p(y)=[p\le Z(y)]\land F(W(y),p).
```

They are increasing on the entire restricted cube and $`J_p\le g`$. The mask uses an AND over the positions where $p$ is one. For the false side use

```math
K_p(y)=[Z(y)\not\le p]\lor F(W(y),p).
```

This mask is an OR over the positions where $p$ is zero. These signals are increasing and $`K_p\ge g`$. **Totality** is used for these comparisons and monotonicity. A promise at $`(W(y),Z(y))`$ gives no control at $`(W(y),p)`$. Each signal switches between positive branches costing at most $`3t+1`$ each, allowing a copy of the encoder, a frozen branch, all mask gates and a final gate. Its comparison uses only the retained ports, with the other weights absorbed into the cutoff.

For each original word $x$, independently choose a row and a column in each array. Place $`x_i`$ at the intersection, one on the rest of the selected row and zero on the rest of the selected column. Fill the remaining positions by all zeros to obtain $`\ell(x)`$, or all ones for $`r(x)`$. Both decode to $x$ and $`\ell(x)\le r(x)`$.

We use [the adaptive tree bound (21)–(22)](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/ports.md#choosing-a-split-after-seeing-all-the-random-choices) and [positive merging](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/proof.md#4-positive-recombination-and-sharing). In the notation there,

```math
\rho=2(d_0/u+d_1/v)\le1/4 .
```

Consequently for any finite list of the above signals $J$ or $K$, there is **one common** choice of rows and columns giving positive circuits $`Z_J`$ on the original $n$ bits satisfying

```math
J(\ell(x))\le Z_J(x)\le J(r(x))
```

for all $x$ and similarly for $K$. The total cost is at most $`(3/2)(3t+3)`$ per signal on average. Indeed each face tree uses one branch per leaf and two gates per merge. The expected leaf bound is at most $`3/2`$ for each signal and expectations add. The earlier proof uses equality of the target at the two endpoints only at the final recovery step. **We need to cover only the possible endpoints**, even though the comparison above holds for all original inputs with the chosen endpoints.

Let $`M=1+n\ln(2L)`$. There are at most $`(2L)^n`$ possible lower endpoints of true words, and at most that many upper endpoints of false words. Suppose the first assertion of (7) fails for every nonempty subset of those true endpoints, with $`\epsilon\lt1`$. Greedily use a signal $`J_p`$ accepting more than an $`\epsilon`$ fraction of the residual set, allowing a **new code** each time. After at most $`\lceil M/\epsilon\rceil\le2M/\epsilon`$ steps the number remaining is at most $`(2L)^n e^{-M}\lt1`$.

Only now choose the common rows and columns. OR the positive substitutes. For a true original word, some signal accepts the chosen lower endpoint. For a false word every signal is zero at the upper endpoint. This gives a positive computation of $h$ for at most

```math
7(t+1)\,\frac{2M}{\epsilon}\lt S_0(h)
```

gates, including the final OR. This contradiction supplies $X$. Dually cover the false upper endpoints by zeros of $`K_p`$ and AND their positive substitutes to obtain $Y$. The two arguments can choose different rows and columns because each derives a separate contradiction.

This is a use of the [supervisor's residual-fraction argument](https://github.com/amcnamara/research-complexity/blob/3f87b2fd16da787a58a870a875232ecea4340871/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/majority.md#proof). Using all the raw inputs in that argument would cost the logarithm of their full cube size. Here the number of **original** bits times the logarithm of the array area suffices. No union bound over the possible circuits is needed.

## Reading the obstruction

Group the nonretained ports by equality of their functions on the restriction. Write $k$ for the number of distinct functions, ignoring repetition. A group receives one common bit in every pattern below. In particular $`p=Z(x)`$ works at each true input, and likewise on the false side. Hence each pattern has mass at most $`\epsilon`$ on each of $X$ and $Y$, so $`2^k\epsilon\ge1`$.

A stronger consequence concerns **all small certificates at once**. On a true word fix the retained values. To certify one using a subset of present groups, it suffices and is necessary that setting just those groups to one and all others to zero gives one. For a zero use the opposite test on a subset of absent groups. By a union bound, on either set the fraction admitting such a certificate on at most $j$ groups is bounded by

```math
\epsilon\sum_{i=0}^j\binom ki .
\qquad (8)
```

This assertion permits the subset to depend on the input and on the entire code. The certificate is for the bit with repeated coordinates identified, with retained values fixed. The underlying circuit must still be total on the full independent cube.

## A one-NOT family with an actual total code

For the following quantitative consequence use the [earlier majority price, (1) with its small input count](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#statement) under the sparse matching premise. Along an unbounded sequence of caps $s$, take $h$ on $`n=s^{o(1)}`$ bits with a total increasing raw-majority source of size at most $s$ and $`S_0(h)\ge s^{2-o(1)}`$. Its frozen branches are positive and ordered. All that follows uses the exact version.

Take the largest power of two $`L=2^\ell`$ at most $`s/(n\log_2 s)`$. For each input of $h$ supply all $`\ell+1`$ rectangles of area $L$ with row counts $`2^i`$, $`0\le i\le\ell`$, on disjoint raw bits. Decode each by OR of row ANDs, and take the OR of the results for that input. Call these $n$ positive outputs $`D'_i`$. Set $`g=h(D')`$. This is [the earlier choice of shapes](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/ports.md#choosing-the-aspect-ratio-after-seeing-the-circuit) at a new scale. There are $`N=n(\ell+1)L=\Theta(s)`$ bits since $`\ell=(1-o(1))\log_2 s`$. The additional gates cost $`N-n`$ once. If needed discard inessential inputs of the supplied **circuit cone** before choosing its source parameters. Here the majority reads every one of the $n$ wires, so all arrays are used by the supplied DAG.

There is a systematic total code with $`s^{1+o(1)}`$ ports plus gates. Use the $N$ raw bits first, followed by $`N+1`$ copies of each $`D'_i`$, plus constant ports as in [the decoder for (5)](criterion.md#paying-for-raw-majority-and-all-original-inputs) with threshold $`\lceil n/2\rceil`$. This has $`2((N+1)n+N)`$ independent positions. The positive decoder recovers each $`D'_i`$ on the image and the majority of the decoded vector agrees with the independent majority on **every** port word. Thus the independent output is exactly $h$ of the decoded vector, also on inconsistent port values. Use its two frozen branches there. Pay once for all masks, decoder gates, branch gates and the NOT. A [Batcher sorting network](https://doi.org/10.1145/1468075.1468121) computes majority on $r$ ports for $`O(r\log^2(r+1))`$ binary gates. For example, pad to a power of two by zeros, sort two halves recursively and merge in bitonic order by reversing one sorted half. A binary cyclic interval of ones compared across opposite pairs gives either an empty lower half or a full upper half. The other half again has cyclically consecutive ones. Recursing on the halves sorts the merge with $`O(r\log r)`$ comparators, each one AND and one OR. Adjust the output index for the original threshold.

The full $`D'_i`$ have worst zero certificate size $`2L-1`$ and worst one certificate size $L$. A zero must block each of the $`2L-1`$ disjoint rows. A one needs a full row, and the row of length $L$ can be the only full row. The copy operation is applied to a vector of different large-certificate functions. This differs from sending copies of the original guard. There is no assumption that a redesign must use these functions.

Indeed choose **any** of the available shapes with $`u,v\ge32`$ and fix the others to zero. For every fixed $`1\le\alpha\lt2`$ and price $`t=s^{\alpha+o(1)}`$ the sets in (7) give

```math
\epsilon\le s^{\alpha-2+o(1)},\qquad
k\ge(2-\alpha-o(1))\log_2 s .
\qquad (9)
```

Take as retained ports all those meeting both certificate bounds on that restriction. Then (9) counts **distinct remaining functions**, for every total encoding of this price even with a different guard implementation or different branches. In particular for a near-square array the remaining ports each need more than $`\min(u,v)/16=N^{1/2-o(1)}`$ coordinates in a certificate somewhere. If every port met the bounds then $`k=0`$ and (7) instead forces $`t\ge s^{2-o(1)}`$. The same conclusion holds when the product of the two global certificate maxima is at most $`L/2048`$ by choosing the first power of two $`u\ge32d_0`$, as in the cited shape argument. The sets in (7) may differ between shapes.

Thus the family has ordinary one-NOT size $`O(s)`$, a total code of price $`s^{1+o(1)}`$, and a near-square obstruction to replacing the difficult ports by a small collection of successful patterns. Equations (7)–(8) are unconditional inequalities. The actual size separation in (9) uses the earlier price. The bounds do not exclude polynomial total codes in general.
