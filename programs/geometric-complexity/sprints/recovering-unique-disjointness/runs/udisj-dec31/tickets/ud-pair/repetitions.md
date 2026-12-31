# A larger exact copy by repeating bits in both banks

This sharpens the tradeoff in [the first partition test](partition.md) at `a4ac09f91123b776256b82e65c977517b6daade1`. The same negative lift and **one primary price** still work for all the listed partitions. We now reach a large range of $b$ without assuming it polynomial. There is no new bound in this note for the case where both widths are large.

Use the same parameters $`s=r/8`$, $`t=gs`$, $`m=32t`$, $`H=m^2/32`$, $`d=t^2`$, $`2m+2t\le n`$. Require $`Mt\lt2^{r/32}`$, where $M$ includes the extra zero space. The list can concern **only** the negative lift. For any integer $`k\ge1`$ put

```math
       p_k=\binom{k+1}2,\qquad L=\lceil\log_2(2k)\rceil,\qquad u=16kL .
```

**Alternative.** For each listed partition, with $`L'_Q`$ the actual slack direction space on the primary face,

```math
 d-\kappa(L'_Q,\mathcal B)\le ts(u+k-2)
 \qquad\text{or}\qquad
 b\ge D-p_k+\left\lceil(3/2)^k\right\rceil .                          \qquad (15)
```

When the first inequality fails we obtain the entire smaller correlation polytope up to translation, hence all the requested rows and columns at residual zero. There are no product bits to store on this face. The positive partition charge at the primary face is still at least $d$. The [one-column proof](partition.md#4-turning-the-deficit-into-one-exact-table) also works on this new primary face with its original constants. Choose the test according to $k$.

**Consequence.** Suppose $a$ is polynomial and choose just the partition from a minimizing negative tree in [Section 5](partition.md#5-from-physical-groups-to-a-width-product). If

```math
              a\,w_Q\le Hd/4 ,
```

then $`\kappa(L'_Q,\mathcal B)\le2a\,w_Q/H\le d/2`$. Take $`r=\Theta(\log n)`$ large enough for the list and $`g=\lfloor n/(9r)\rfloor`$. Choose $`k=\lfloor g/(64\lceil\log_2(2g)\rceil)\rfloor`$ for large $n$. Then $`u+k-2\lt g/2`$, so (15) gives

```math
                   b\ \ge\ 2^{\Omega(n/\log^2 n)}.                    \qquad (16)
```

Since $`H,d=\Theta(D)`$, this applies in particular if $`a\,w_Q=o(D^2)`$. For polynomial $b$ the first alternative with $`k=\lfloor\log_{3/2}b\rfloor+1`$ loses only $`O(n\log n\log(b+1)\log\log(b+3))`$ from $d$.

## 1. Let the right bank have many simultaneous choices

Keep the left selection and its saved spaces $`E_i(u_i)`$ from [the binary column argument](partition.md#2-selecting-binary-columns-in-batches), one space per left index per listed subspace. Each has dimension less than $`m/2`$. Choose the right columns in $g$ batches of $s$ with disjoint row supports across batches. At the start of a batch add the span of all earlier right columns to each saved space. The dimension is at most $`m/2+t=17m/32`$.

For each enlarged space take a set of coordinate readings of size its dimension injective on it. Draw $r$ unused coordinates without replacement. For a fixed space, at each draw the conditional probability of selecting one of its readings is at most $`(17m/32)/(3m/4)=17/24`$. Thus the expected value of two to the power of the number selected is at most $`(41/24)^r`$. The probability of selecting at least $`13r/16`$ is at most

```math
                 (41/24)^r 2^{-13r/16}\le2^{-r/32},
```

since $`41^{32}\lt2^{25}24^{32}`$. One batch succeeds for all $Mt$ spaces. On vectors supported there, the enlarged spaces have dimension at most $`13r/16`$. With the preceding columns of the same batch included the dimension is still at most $`15r/16`$. By $`Mt\,2^{15r/16}\lt2^r`$ we can take each next binary column outside all these spaces. The same last-index proof gives independence modulo each listed space.

Permit zero or one choice per right batch, enforcing the sum of the within-batch pair penalties as on the left. All selector pairs with exactly one choice on each side remain available. The span in the mixed data coordinates is exactly the same kind of space $W$ as in [equations (7)–(8)](partition.md#3-one-face-charges-every-listed-partition). In particular the simultaneous charges there apply. Identify $W$ with the space of $`t\times t`$ selector matrices. Write $Z$ for the negative direction space in those coordinates and $`h=d-\dim Z`$. Use the quotient by $Z$, which makes the negative image constant.

## 2. Disjoint sums for several linear maps

Suppose $k$ linear maps on $`\mathbb R^g`$, possibly to different spaces, each have rank at least $u$. There exist $k$ binary vectors of length $g$ with disjoint supports whose images are independent under **every one** of the maps.

Independently at each position choose one of the $k$ vectors to receive a one with probability $`1/(2k)`$ each, and give all of them zero with probability $`1/2`$. To analyze one map, take $u$ independent images of coordinate axes and compose with a linear reading sending those images to the standard basis in $`\mathbb R^u`$. Condition on all choices outside these $u$ positions. The $`u\times k`$ matrix of the resulting images has independent rows. Each is a fixed offset plus zero or one of the unit vectors, with the indicated probabilities. The offsets may be dense and different.

If the columns are dependent, take a minimal dependent set of size $l$. Its rank is $`l-1`$, so some $`l-1`$ rows restricted to those columns determine its one-dimensional kernel. Every coordinate of a spanning vector is nonzero by minimality. For fixed choices of the columns and these rows, reveal the determining rows alone. If the rank or the nonzero-coordinate condition fails, this choice cannot witness the event. Otherwise every further row must annihilate a fixed vector with $l$ nonzero coordinates. Its scalar random increment has mass $`1-l/(2k)`$ at zero and at most $`l/(2k)`$ at any other value. Even after the offset the probability of vanishing is at most $`1-l/(2k)`$.

The failure probability for one map is bounded by

```math
 \sum_{l=1}^k \binom kl \binom u{l-1}
       \left(1-\frac l{2k}\right)^{u-l+1}
 \le \sum_{l=1}^k (ku)^l\,2^{-7Ll}
 \le \frac{1}{2^{3L}-1}\lt\frac1k .                                  \qquad (17)
```

Indeed $`(u-k)/(2k)\ge7L`$, $`1-x\le2^{-x}`$ on the unit interval and $`ku=16k^2L\le(2k)^4`$ since $`L\le k`$. The union bound over the maps needs no common pivot set or conditioning. This proves the assertion.

## 3. Recovering all pairs without storing them

If the first inequality in (15) fails then $`h\gt ts(u+k-2)`$. Choose $h$ matrix units independent in the quotient by $Z$. Retain one available selector in each left and each right batch independently and uniformly. Each chosen unit survives with probability $`1/s^2`$. Fix a choice preserving at least $`h/s^2`$ such units. In the resulting $`g\times g`$ array let $`z_{ij}`$ be the images of its units in the quotient. Their joint rank exceeds $`g(u+k-2)`$.

Select $k$ rows successively. Before each choice quotient further by the span of **all** entries in the earlier chosen rows. At most $`(k-1)g`$ dimensions are lost, leaving more than $`g(u-1)`$. Some row has rank at least $u$. For each chosen row record the map taking the right coordinate units to this row's entries modulo its own predecessors.

Apply Section 2 to these $k$ maps. Write $`J_j`$ for the disjoint supports obtained, and $`i_a`$ for the chosen rows in order. The $`k^2`$ vectors

```math
                      \sum_{l\in J_j}z_{i_a l}
                      \qquad (1\le a,j\le k)
```

are independent in the original quotient by $Z$. In any nonzero relation, reduce at the last participating row modulo all its predecessors. This contradicts independence for that row's map.

Now allow the left selector at $`i_a`$ to be a free bit $`x_a`$. Repeat $`x_j`$ on all right selectors in $`J_j`$, and fix every other selector to zero. These settings are legal because we kept only one selector per batch on each side. Impose equalities of bits by squared differences and zero settings by unit penalties. Their common zeros on the primary face are exactly the stated assignments. In the quotient each output is the combination of the independent vectors with coefficients $`x_a x_j`$. A linear map therefore reads all these coefficients. Read singles on the diagonal, keep one copy of each unordered pair and note that the negative projection is still constant up to the fixed translation.

All selectors and data bits now depend linearly on the free bits. Thus the target face has dimension at most $`p_k`$, with equality by the recovered display. A final generic exposing price as in [the first proof](partition.md#4-turning-the-deficit-into-one-exact-table) preserves the negative constancy, lets us discard at least $`D-p_k`$ positive rows and gives (15) by [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). This uses the support on the entire selected face, with one preimage per subset shared across every price.

**Comparison.** The [joint rank argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-070827-joint-rank.md) at `3e4c4bce9ecfd670c49607e09eaf8d9f6ba865f7` and the [signed block argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md) at `4fb0c1f3ce447158382aca48a71d56ee2f2c2d13` use rank through earlier stars and disjoint indicators. Here (17) needs rank proportional to $`k\log(2k)`$ independent of the input length $g$, even with arbitrary offsets in each map. It applies after the group restrictions on the actual two slack spaces. This is an author derivation. It gives no upper bound on the widths of arbitrary optimal lifts.
