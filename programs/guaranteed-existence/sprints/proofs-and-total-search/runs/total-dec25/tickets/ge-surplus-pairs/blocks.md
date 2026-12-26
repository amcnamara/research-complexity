# Sparse omissions can force exponential mass

[Full board and upper bound](upper.md) · [Signed table checks](blocks.py)

For $n$ even let $`T(n,b)`$ be the cost on $`m=2n`$ rows with the same $b$ disjoint pairs of holes omitted from functionality in every row. In the real pointwise model of [the upper bound](upper.md), uniformly in $`0\le b\le n/2`$,

```math
\log T(n,b)=\Theta(\log n+b^2/n). \qquad (7)
```

Consequently polynomial cost holds exactly along sequences with $`b=O(\sqrt{n\log n})`$. A perfect matching costs $`\exp(\Theta(n))`$ although only a $`1/(n-1)`$ fraction of the within-row pairs were removed. The result below uses a single signed measure against **all** columns. If its total is $`M\gt0`$ and every column has absolute mass at most one, pairing it with an identity gives $`T(n,b)\ge M`$ by the triangle inequality. This applies to arbitrary cancellations.

## The signed pair

On two holes with at most one mark per hole use letters from $`\{0,\ldots,R\}`$ for $`R\ge4`$. A letter is zero for an empty hole, otherwise it names the row. A conjunction in one hole restricts its letter to the empty set, a nonzero singleton or a set containing zero. For distinct nonzero $`i,j`$ use the signed table

```math
\begin{aligned}
\nu_R(0,0)&=1,&
\nu_R(0,i)=\nu_R(i,0)&=-2/R,\\[0pt]
\nu_R(i,i)&=-4/R+8/R^2,&
\nu_R(i,j)&=8/R^2 .
\end{aligned} \qquad (8)
```

Writing $p$ for the number of distinct nonzero labels used, its generating polynomial is

```math
H_R(y)=\sum_{u,v}\nu_R(u,v)y^{p(u,v)}
=1+\lambda(y^2-y),\qquad \lambda=8-8/R . \qquad (9)
```

In particular its total is one. The instance $`R=4`$ is the two-hole table in [the mixed-row argument](../ge-surplus-mixed/threshold.md). We need a variable number of labels for the sharper estimate.

**Calibration.** Every product of the allowed sets has absolute mass at most one. For a nonzero singleton against a set containing zero, the sum lies between $`-6/R+8/R^2`$ and $`6/R-8/R^2`$ by adding all negatives or all positives to the entry at zero. Individual entries also have modulus at most one. For two sets containing zero let $`s,t`$ count their nonzero labels and $c$ the size of the nonzero intersection. Their sum is

```math
1-2(s+t)/R+8st/R^2-4c/R. \qquad (10)
```

For the lower bound take $`s\le t`$ and replace $c$ by $s$. The result is linear in $t$ between $`t=s`$ and $`t=R`$, with endpoint values $`1-8s/R+8s^2/R^2`$ and $`-1+2s/R`$, both at least $`-1`$. Complementing both nonzero sets preserves (10). For the upper bound we can therefore take $`s+t\le R`$, discard the negative intersection term and use $`4st\le(s+t)^2\le R(s+t)`$.

## Filling the same rows with two types of blocks

Take $`q=\min(b,n/2-1)`$ of the omitted pairs. Treat the $`h=n-2q\ge2`$ other holes as singletons, even when the missing matching was perfect. First work with $`m-1`$ rows. Assign four private labels to each chosen pair and one to each singleton by a joint uniform injection into the rows. This fits because

```math
4q+h=n+2q\le 2n-1 .
```

On each pair use (8) with $`R=4`$. On each singleton give its assigned label weight two and the empty hole weight minus one. Multiply these weights and average over injections to obtain a relabeling-invariant signed law $L$ of total one. Only a chosen pair may share a nonzero label.

To check any literal cube first fix all pair labels. The pulled-back pair tests still have the form used in calibration. There are $`2h-1`$ labels left, with the singleton injection uniform there. If $a$ singleton holes are pinned positively, those labels must be distinct and still available or the mass vanishes. All unpinned singleton factors are in $`\{-1,0,1\}`$. The absolute conditional mass is therefore at most

```math
2^a/(2h-1)_{\underline a}\le1,
```

where the denominator is a falling factorial with smallest factor at least $h$. The same bound survives averaging over the pair labels. This joint injection prevents extra within-row violations between blocks. The averaging pays for positive singleton pins that a fixed injection would overcharge.

## Extension and growth

Use the row deletion of [Tripodo, Lemmas 8–10](https://hexagonmath.org/pdf/2611.01187v1#page=3) as in [the mixed-row formula (5)](../ge-surplus-mixed/threshold.md). Give each word on $m$ rows the weight of any one word on $`m-1`$ rows having the same zero positions and equality pattern of nonzero letters. Such words exist since there are just $`n\le m-1`$ holes. Give every board with a same-hole collision weight zero. Every retained within-row source has zero weight throughout its support. Imposing any empty-row source deletes that row and returns $L$ on the others, so the mass of every refinement has modulus at most one.

For a pattern with $p$ distinct nonzero labels the number of realizations grows by $`m/(m-p)`$. The resulting total is

```math
\begin{aligned}
M&=m\int_0^1 \mathbb E_L x^{m-1-p}\,dx\\[0pt]
 &=m\int_0^1 x^{n-1}(2-x)^h(6-6x+x^2)^q\,dx\\[0pt]
 &=m\int_0^1(1+v)(1-v^2)^{n-1}
 \left(1+\frac{2v}{(1+v)^2}\right)^q\,dv .
\end{aligned}\qquad (11)
```

Indeed the expectation is a finite signed sum, distinct counts add across blocks and $`x^2H_4(1/x)=6-6x+x^2`$. The last substitution is $`v=1-x`$.

For $`0\le v\le1/2`$ the log integrand without $m$ is at least $`-2nv^2+qv/2`$, by $`\log(1-z)\ge-2z`$ for $`0\le z\le1/2`$ and $`\log(1+z)\ge z/(1+z)`$ for $`z\ge0`$. For $`q\ge1`$ integrate over $`[q/(16n),q/(8n)]`$ to get

```math
T(n,b)\ge M\ge (q/8)\exp(q^2/(64n)). \qquad (12)
```

Independently the uniform distribution on maps, scaled by $`n^2`$, has each column mass at most one. Only same-hole collisions can contribute, and their unscaled probabilities are $`1/n^2`$. Taking the larger lower bound and using (1) proves (7). The exponential lower bound already works with at most one mark per hole and at most two per row. No restriction on the boards occurs in (1).

## Why the placement matters

For an arbitrary graph of omitted pairs on the holes, identical in every row, let $k$ be its matching number. Any identity using the remaining sources works when just a maximum matching is omitted. Thus (7) gives the lower bound $`\Omega(\log n+k^2/n)`$ on log mass for every such graph.

**Bounded component size.** If each connected component has size at most a fixed $H$, the log mass is $`\Theta_H(\log n+k^2/n)`$. To prove the missing upper bound group by components. In the count for $B$ all cross-group pairs remain available. Ignore any retained sources within groups. For a group of size $`h\ge2`$ interpolate the proxy of (2) by solving

```math
f(a)=\sum_{i=0}^h c_i(x)(i/h)^a=x^{h-a}
\quad(0\le a\le h),\qquad 0^0=1 .
```

Use the sum also for higher counts. The Vandermonde matrix is fixed and invertible, so the coefficients are polynomials with bounded derivatives depending only on $H$. At $`x=1`$ only $`c_h=1`$ is nonzero. Each basis function has ordinary cost one by testing emptiness on a random subset of rows with independent inclusion probability $`1-i/h`$. Hence the ordinary cost of $f$ is at most $`1+C_H v`$. Its defect has ordinary cost $`O_H(m)`$ since $a$ is a sum of row activities of cost at most two each. This defect vanishes for $`a\le h`$. Partition the complementary case by the first $`h+1`$ active rows and their first marked positions in the group. Every such mask forces a same-hole collision by pigeonholing. This converts the defect to columns for an extra factor of at most $`(mh)^{h+1}`$.

There are at most $k$ nonsingleton groups, since each contains a disjoint edge. In (3) their combined price is at most $`\exp(C_H k v)`$. Bound the singleton price by $`(1+v)^n`$ and integrate as in (6). This gives $`n^{O_H(1)}\exp(O_H(k^2/n))`$ on the full board.

**A common hole.** Omitting a star of any size costs at most $`O(n^{7/2})`$. Partition on the central hole by no marks, a specified unique mark, or the first two marked rows with earlier positions through the second otherwise zero. The last masks are already collision columns. In each of the other $`m+1`$ cases discard the hole and its possible marked row. Retain any $`2(n-1)`$ remaining rows. All within-row sources on the remaining holes are available. An empty row there is empty in the full board by the case mask. Multiply the singleton construction of (1) by this mask. Its proof is independent of parity, so this adds at most $`O(n^{5/2})`$ per case. More generally for a vertex cover of fixed size $c$ partition each of its holes in this way. Stop at the first collision and otherwise discard at most $c$ rows. This gives $`O_c(n^{c+5/2})`$ for $`n\gt c`$. Thus at the **same** $`n/2`$ missing edges per row, a star permits polynomial cost and a matching requires exponential cost. We have no matching-number upper bound here for arbitrary growing components.
