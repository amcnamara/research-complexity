# A movement charge that allows a preview

Use the [grid, input order and variables](layout.md) there. Let $`0\lt \lambda\le1`$ be fixed and $`m=kp`$, $`p=k^2`$. A fixed finite-control machine starts at the prepared cut with one local work head, fixed finite alphabet and a separate forward input that can hold and has a permanent marker. A step reads the current symbols, can change only the old work cell, and moves each head by at most one. Fresh coins are independent of all data, selectors and preparation. There is no clock, address query, input rewind, reset or intermediate answer. Count work displacements $`M`$ through the final answer. Drain any early answer with stationary work head and no new coins.

The selectors $`b`$ are jointly uniform independent of **all** the data, preparation and coins. No independence of preparation from the data is required in this file. We count only halting runs. This permits later comparisons with a law under which the machine could run forever.

## Pairs of early sources

Take $`S`$ to be the first $`R=\lfloor q/k\rfloor`$ full rows of a block, so $`\mu=R/k\ge\lambda/2`$ for large $`k`$. For every orientation $`e`$ and every target $`w`$ on the **entire** grid, list the early source ports

```math
\{(v,j):v\in S,\ j\in J_e,\ T_jv=w\}.
```

Take all unordered pairs in each list, as edges on the corresponding source vertices, retaining multiplicity. A list has at most three entries. Each vertex has at most twelve incident edge ends since it contributes three ports per orientation, each paired at most twice. The proof uses two kinds of pairs.

* Every $`H_j`$ or $`V_j`$ edge internal to $`S`$ occurs, paired with the identity at the destination.
* Each vertical unit pair $`(a,c),(a+1,c)`$ inside $`S`$ occurs, using $`V_1(a,c)=V_0(a+1,c)`$. The shared target may be outside $`S`$. Similarly $`H_1(a,c)=H_0(a,c+1)`$ supplies horizontal unit pairs.

**Large cuts.** There is a constant $`0\lt \sigma\le1`$ depending only on $`\lambda`$ such that any bisection of $`S`$ cuts at least $`\sigma p`$ edges for all large $`k`$. Allow the two sides to differ by one.

This follows from the [inside strip candidate](../tape-reuse-inside/strip.md) at `2b05000a47210cfb7eb73ad6ca3ec81c5f86c821`. The following short proof for the larger graph gives the precise dependencies. It uses the common-target shortcut pointed out there and avoids the induced graph's routing argument.

Suppose a sequence has $`o(p)`$ cut edges. On the full torus let $`f`$ be $`+1,-1`$ on the sides and zero elsewhere. Its mean is at most $`1/p`$ in magnitude and its normalized squared norm is $`\mu`$. Both unit translations and $`H=H_0`$ change $`f`$ by $`o(1)`$ in norm. For a vertical unit step the boundary of $`S`$ costs only $`2k`$ positions. For $`V=V_0`$, the number of $`v,Vv\in S`$ is at least $`R^2`$. Indeed it is $`g_0\sum_h R_h^2`$, where $`g_0=\gcd(2,k)`$ and $`R_h`$ counts early rows of residue $`h`$ modulo $`g_0`$. Each compatible row pair allows exactly $`g_0`$ columns. The two signs agree except on $`o(p)`$ of these pairs. Consequently

```math
\langle f,f\circ V\rangle\ge \mu^2-o(1).
```

Expand in the characters $`\exp(2\pi i(xa+yc)/k)`$ with centered integer frequencies. Fix an integer $`n\ge1`$. By orthogonality, the sum of the two translation energies weights each squared coefficient by $`4\sin^2(\pi x/k)+4\sin^2(\pi y/k)`$. Thus outside $`8n\max(|x|,|y|)\le k`$ the mass is $`o_n(1)`$, tending to zero with $`k`$ for fixed $`n`$.

Within this square take $`B`$ where $`0\lt |y|`$ and $`|x|\le |y|`$. Its images under the transposes of $`H^{2j}`$ for $`0\le j\lt n`$ are disjoint. At fixed $`y`$ the first coordinate $`x+4jy`$ stays within radius $`|y|`$ of centers spaced by $`4|y|`$, with no wrap. Each image carries the mass of $`B`$ up to $`o_n(1)`$ by telescoping the difference under $`H`$ and projecting. Thus $`B`$ has mass at most $`1/n+o_n(1)`$. In the remaining nonzero cone $`C`$, $`|y|\lt |x|`$. The transpose of $`V`$ sends $`(x,y)`$ to $`(x,2x+y)`$ outside $`C`$, again with no wrap. For the projection $`f_C`$ the inner product with $`f_C\circ V`$ is zero. Hence

```math
|\langle f,f\circ V\rangle|
\le 2\|f\|_2\|f-f_C\|_2 \le 2\sqrt{1/n+o_n(1)} .
```

The upper limit as $`k`$ grows followed by $`n\to\infty`$ gives a contradiction. The modular disjointness and separation statements are exactly `Inside.pack` and `Inside.separate` in [Cones.lean](../tape-reuse-inside/Cones.lean), replayed at the stated revision. The rest of the Fourier proof is by hand.

## From one bisection to movement

Let $`g\ge1`$ bits encode each work symbol. Set $`\delta=\sigma/72`$ and

```math
W=\lfloor\delta p/(32g)\rfloor.
```

Call a pair long if the work positions at the starts of the steps advancing past its two source bits differ by at least $`W`$. In block $`i`$ let $`u_i(e)`$ count long pairs of orientation $`e`$. Predict the minimizing orientation, ties zero. These positions are determined through the advance past the last early bundle. Only a subsequent step can use $`b_i`$. The prediction uses no offset.

Tile the tape by length-$`W`$ intervals at any offset from the prepared head. Each input bit belongs to the departing tile at its advance. Cut visits immediately after advancing past the last early bundle in every block. If a tile owns more than $`\delta p`$ zeroth ports of $`S`$ in the block, call that block heavy. Split the most populous such tile, leftmost on ties, at the cut. A label is the tile and its number of previous splits. Save the chosen tile contents just after the write, even when the head is elsewhere.

Let $`t_i`$ count distinct targets on the whole grid for which some selected source in $`S`$ differs in label from the target. A long selected pair is in different tiles, so at least one differs from the target. Thus $`u_i(b_i)\le3t_i`$. A heavy block gives $`t_i\gt \delta p`$ from the identities alone, and the saved contents cost at most $`t_i/32`$ bits. Let $`M_i`$ count movements inside bundles of $`S`$, from each zeroth advance up to but excluding the last port's advance. The intervals include any holds there and are disjoint.

In a light block sort the vertices by the work positions of the zeroth advances and bisect in this order, breaking ties by input order. Let $`x`$ be the last position in the first half. Discard crossing edges touching zeroth positions in $`[x-W,x+W]`$. At most three tiles are involved, so at most $`36\delta p`$ edges are lost. For any other crossing edge, the zeroth positions are more than $`2W`$ apart. Unless the pair is long, some endpoint's bundle incurs at least $`W/2`$ moves to reach its port. At most $`24M_i/W`$ edges can be charged this way by the degree bound. Therefore

```math
\sigma p \le 36\delta p+24M_i/W+u_i(0)+u_i(1).
```

On an error the last two counts sum to at most $`2u_i(b_i)\le6t_i`$. This gives $`\delta pW\le Wt_i+M_i`$ on every error, including heavy blocks. For $`t=\sum_i t_i`$ and error count $`E`$, the **same** forecast satisfies at every offset

```math
\delta pW E\le Wt+M. \qquad (1)
```

## Feedback and unobserved predictions

Fix the data, the preparation and a chronological sequence of draws. Along any selector prefix the history through exposure of the next bit is common. If that exposure never occurs, define an arbitrary prediction at that node. Thus a deterministic prediction tree exists and agrees on all halting paths, even when an independent draw of a selector would lead to nontermination. Its set of errors recovers the selector vector recursively, by following each prediction or its complement. The bit vector is uniform under this fixing. Hence the chance of a halting path with $`E\lt k/4`$ is at most

```math
\gamma_k=2^{-k}\sum_{j=0}^{\lfloor k/4\rfloor}\binom{k}{j}
\le 2^{-k(1-h_2(1/4))}.
```

The volume inequality follows by assigning independent bias $`1/4`$ to the errors. This argument uses the [earlier feedback test](../tape-reuse-inside/inside.md#a-posterior-bound-with-feedback). It bounds the event **before** any selection on crossing counts or answers. In particular, across all offsets combined the chance of a halting path with $`M\le\delta Wm/8`$ and **some** offset with $`t\lt \delta m/8`$ is at most $`\gamma_k`$ by (1).

## Finite tests

Run `python3 -B pairs.py`. [The test](pairs.py) checks incidence, degree and unit steps on all 594 initial strips for sides two through 34. It encounters 52,360 pairs at targets outside the strip. Using the actual median cut in place of its asymptotic lower bound, it checks 3,655 heavy and 1,735 light offsets. It includes coincident positions, separated positions, movement within bundles and arbitrary signed positions from a fixed random seed. It charges only forced target separations, giving every target free late placement. These tests check the accounting. The asymptotic cut bound rests on the argument above.
