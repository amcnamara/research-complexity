# Deleting a visible parity class has an adaptive price

LIFT · [notation and model](comparison.md) · candidate obstruction

Let $G$ be the subgroup of coordinate flips preserving both parities. Identify it with $C$ via the all-positive word. Take any surjective homomorphism $`\pi:G\to\{\pm1\}^\ell`$ onto $`q=2^\ell\ge2`$ points. Its coordinates are sign products. Take any $`1\le r\lt q`$ fibers and write $D$ for their union in $C$. For a weighted label $u$ consider

```math
 E_D(u)=\sum_{z\in C\setminus D}\min(u_z,h)-\sum_{z\notin C}u_z .
```

**Bound.** For $`N=B_n^2\ge12`$ this wordwise subadditive score costs at most $`hN c`$ per label, where

```math
 c^2=\max\left\{
 \frac14,\quad \frac{1+6/N}{1+4/(q-1)},\quad
 \frac{q-r}{q}\left(1+\frac{q-1}{(n-1)^2}+\frac{6q}{N}\right)
 \right\}.
 \qquad (4)
```

Thus for fixed $q,r$ the limiting price ratio is strictly below one. This is a price on arbitrary visible quadratics, including those crossing the blocks.

## Proof by projecting paired words

Use the individual disagreement estimates from the [receiving induction, paired words and closing count](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md). Let $`a_z=\mathbf1_{C\setminus D}(z)\min(u_z,h)/(hN)`$, $`b_z=\mathbf1_{C^c}(z)u_z/(hN)`$, $`a=\sum a_z`$, $`b=\sum b_z`$ and $`e=a-b`$. The only modification of the receiving paired inequality is to decrease some nonnegative hits to zero. For $`g\in G`$ set

```math
 R_g=\sum_z(a_z a_{zg}-b_z b_{zg}),\qquad
 W_g=\prod_{i=1}^2 B_{d_i}B_{n-d_i},
```

where $`d_i`$ counts the flips in block $i$, and $`B_0=1`$. The receiving proof gives $`R_g\le W_g/N^2`$ except possibly at the empty and full flip, each bounded by $`a/N`$. Indeed crossing terms cancel at a fixed disagreement, and removing hits only decreases the positive product. A positive weight is absorbed into the log constant, zero is immediate and continuity covers limits.

The distribution $`W_g/N^2`$ is the difference of two independent uniform points on a product of central count slices. Each prescribed disagreement of size $`d_i`$ in a block splits its flips equally between the two points, leaving $`\lfloor(n-d_i)/2\rfloor`$ common negative signs. This gives the displayed factors.

For any nontrivial character of $G$, its mean under this difference law is at most $`1/(n-1)^2`$. Indeed it is a square of a character mean on the product slice, extending the character to the full cube by a product of coordinates. In at least one block this extension uses $`1\le k\le n-1`$ sites. For even $n$, let $`p_k`$ be the expectation of a product of $k$ signs on the central slice. Multiplying by the sum of signs gives $`k p_{k-1}+(n-k)p_{k+1}=0`$ and $`p_1=0`$. Thus odd means vanish and the even magnitudes decrease from $`|p_2|=1/(n-1)`$ to the midpoint. Complementation preserves magnitude. For odd $n$, use the even slice in $`n+1`$ sites conditioned on the last sign being negative. The mean is the difference of its means of orders $k$ and $`k+1`$, one zero and the other at most $`1/n`$ in magnitude.

Let $`a_i`$ be the total of $`a_z`$ in projection fiber $i$. Sum the bounds on $`R_g`$ first with weight one and then with weight $`q\mathbf1_{\pi(g)=1}`$, where $1$ denotes the identity of the image. The second weight is the sum of the $q$ characters of the quotient pulled back to $G$. The unrestricted negative sum is at most $`b^2`$ in magnitude, and the restricted one at most $`q b^2`$. We obtain

```math
 a^2-b^2\le1+2a/N,\qquad
 q\sum_i a_i^2-q b^2\le1+\frac{q-1}{(n-1)^2}+2q a/N.
 \qquad (5)
```

This also gives a stability test. For any sequence of masks on the hit side with $`e\to1`$, (5) forces $`a\to1`$, $`b\to0`$ and $`\sum_i(a_i-a/q)^2\to0`$ for every fixed image size, uniformly even if the parities change with $n$. Here the first inequality bounds $a$ once $`e\gt1/2`$, and then $`e(e+2b)\le1+o(1)`$.

To get (4), assume $`e\gt1/2`$. Then $`a/2\le a^2-b^2\le1+2a/N`$, so $`a\le3`$. If $`(q-1)b\ge2e`$, use $`a^2-b^2=e^2+2eb\ge e^2(1+4/(q-1))`$. Otherwise Cauchy on the $`q-r`$ remaining fibers gives

```math
 q\sum_i a_i^2-qb^2
 \ge\frac{q}{q-r} a^2-qb^2
 \ge\frac{q}{q-r}e^2 ,
```

since $`2eb\ge(q-1)b^2`$. Apply the second bound in (5). This proves (4).

## Consequence for one law against all scores

For every law $Q$ in the ball, dropping hits in $D$ loses at most $`Q(D)`$ from the score in (2). Thus

```math
 b_n^2 V(Q)\ge\frac{21/200-Q(D)}{4Hc}. \qquad (6)
```

In particular take $`q=64`$, $`r=1`$ and fix the first six visible signs for $`n\ge7`$. Empty this entire heavy fiber, of mass $`H/64\lt\epsilon`$, then exhaust the remaining deletion allowance anywhere in $C$. Add $`\epsilon`$ uniformly to the second cell. This has the exact TV and cell masses of the flat control. Yet the limiting lower coefficient for this law is at least $`(7/150)\sqrt{64/63}\gt7/150`$. This disproves the proposed simultaneous construction for that prefix and every deletion containing one such fiber. It also applies to approximate holes with $`Q(D)=o(1)`$.

In contrast a fixed score cannot prescribe where the deletions will be. The uniform average over choices in the fixed proof is compatible with (6), since the mask here can be chosen after the law is known.
