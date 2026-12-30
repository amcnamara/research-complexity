# A change of split erases the persistence of paired optimizers

**Decision for scale.** Park the lifetime and number of components of this paired relation as scalar costs. On products of two-by-two matching blocks, even the *individual* positive and negative supports, their full projected faces and their optimizing sets in lift coordinates agree at every price. The same marked coordinates have the same marginal sets. At a nonzero price, one split gives $`2^k-1`$ finite bars of any prescribed positive length. An equally cheap split gives none.

## The rule, fixed before prices

Fix maps from two lifts onto $R,Q$ with $R=P+Q$ and mark a binary word of length $k$ on each side. The marks are specified coordinates of a lift. Only their binary values serve as labels. All remaining coordinates may be fractional. For a real price $u$ let $`F_P(u)`$ be the entire maximizing face. Retain all optimal points in both lifts. For an attained positive label $a$ and negative label $c$, take the least infinity-norm distance of $r-q$ from $`F_P(u)`$, over projected points $r,q$ of optimal witnesses with those labels. Our lifts are compact.

At radius $`t\ge 0`$, relate labels at distance at most $t$. Form the simplicial complex of positive labels in which a set is a simplex if **one negative label** is related to all of them. The completing points may differ. This is a Dowker filtration. At radius zero it tests whether the tags allow an exact decomposition $r=p+q$ with $p$ an actual target optimizer. A common negative *point* or an arbitrary fractional tag would be a different test.

## Same description sizes, different relations

Use $`k\ge 1`$, $`\theta\in\{0,1\}`$ and scale $`s\gt0`$. Work in $k+1$ coordinates with

```math
P=[0,1]\times[0,\theta]^k,\qquad H=\{0\}\times[0,s]^k,\qquad
R=P+H,\qquad Q=H.
```

Each unit interval is the projection of the perfect matching segment of $`K_{2,2}`$ to one edge. Independent blocks give the product. For $`1/2\le\alpha\lt1`$, set $`l=s\alpha`$ and $`b=s(1-\alpha)`$. Use the two affine projections

```math
r=(x,z+l a+b a'),\qquad q=(0,l c+b c').
```

Here $`(x,z)\in P`$ and $a,a',c,c'$ are independent unit-cube variables of length $k$. Mark $a,c$. The sum of both coefficients is $s$, so **both projected polytopes** are independent of the split. Neither coefficient vanishes.

Write $u=(p,w)$. Every factor has to maximize separately. Each of the four cube variables has the same optimal box $B(w)$, fixing ones at positive prices, zeros at negative prices and leaving all zero-price bits free. The base factor has all of $`F_P(u)`$, including both endpoints and the full interval if $p=0$. Thus the two sets of optimal lifted points agree across splits, even before reading the marks. The two marginal label sets are each the $`2^j`$ binary corners of $B(w)$, where $j$ counts zero entries of $w$.

The paired discrepancy is zero for $a=c$. Otherwise it is exactly

```math
\Delta=\max\{0,l-b-\theta\}=\max\{0,s(2\alpha-1)-\theta\}.
```

Indeed at a differing bit the mark contributes magnitude $l$, the two unmarked copies can compensate at most $b$, and the two base points (the positive base and the target witness) can compensate at most $`\theta`$. Such a bit has zero price. Choose $a'=c$ and $c'=a$ to leave magnitude $l-b$ there. Absorb up to $`\theta`$ using the base intervals, choosing the two endpoints or a fractional difference as needed. The choices are independent across coordinates. Copy the base exactly on all remaining coordinates. This proves attainment with every other sign and tie allowed.

Below $`\Delta`$ the complex consists of $`2^j`$ isolated points. At and above $`\Delta`$ it is a full simplex. With ordinary homology over any field it has one infinite degree-zero bar and, for $`\Delta\gt0`$, $`2^j-1`$ copies of $`[0,\Delta)`$ in degree zero. There are no other bars. At $`u=(1,0,\ldots,0)`$ take $`\alpha=3/4`$ and $`s=2(L+\theta)`$ to get length $`L\gt0`$. Keep **that same scale** and take $`\alpha=1/2`$ to erase every finite bar. This works also at full dimension $`\theta=1`$. Changing only the scale at the first split changes the length continuously above its threshold. With no tied box coordinate both descriptions give a single label.

## The bill after deletion

With the zero coordinates omitted, each split uses $`1+\theta k+2k`$ interval variables on the positive side and $2k$ on the negative, two inequalities each. The projections have linear size. At rational scales and splits of at most $B$ bits each, sparse indexed descriptions take $`O(k(B+\log(2k)))`$ bits. For integer prices of $W$ bits the common factor has one denominator and exact comparison needs only signs. After clearing denominators, the sums have $`O(B+W+\log(2k))`$ bits. An exponential scale costs only linearly many bits in the exponent.

The two supports together use one layer of $k+1$ physical binary maxima by sharing the positive parts of $`p,w_1,\ldots,w_k`$ and applying affine weights. Their difference is

```math
h_P(u)=\max(0,p)+\theta\sum_i\max(0,w_i).
```

Delete the displayed $H$ on both sides. The replacement is $P$ and a point, costing $`2(1+\theta k)`$ inequalities in total. Removing the extra coordinates of the lifts and fixing the marks to zero leaves a single pair. This deletion is justified by the printed product, with linear work in its description. No factoring procedure for arbitrary pairs is assumed. A signed affine circuit with arbitrary reuse needs exactly $`1+\theta k`$ binary maxima for this exact scalar, at linear wire cost for the upper bound. Indeed a tie-broken branch record fixes an affine output, and there are $`2^{1+\theta k}`$ distinct gradients on open orthants. Finitely many affine formulas cannot cover an open set agreeing with a different affine function. In particular at $`\theta=0`$ the scalar needs one maximum for every $k,s$.

## What the test rules out

The missing implication is from a scalar answer to a required compatible pair of **marked** optimizers. Even a promise to preserve both individual values and all their tied optimizer sets in the above sense does not supply it. This example uses actual optimal lifts and an ambient error in projected coordinates. It does not modify a manifold or assume a theorem about its linking form.

[Chowdhury and Mémoli, v3, Theorem 3](https://arxiv.org/pdf/1608.05432v3#page=4) compare the two sides of nested relations by compatible homotopy equivalences. Here the relation itself changes. The [earlier scalar control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-cost/scalar.md), [marked pairing](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-cost/paired.md) and [witness comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/scope.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` distinguish scalar costs from physical readings and witness conversion. The new test varies the split inside fixed individual projections and computes the entire change in this filtration. Priority is open.

[Exact check](paired.py) runs with Python 3 from this directory. For $`\theta=0`$ it tests $`1\le k\le3`$, three scales, three splits and three prices per coordinate. It checks 1,053 pairs of scores (801 with ties), 2,322 tag pairs and the relation columns at the threshold and surrounding levels. It separately tests the one-coordinate interval compensation for $`\theta=1`$. Fractional attainment and the general bar calculation are hand arguments. No independent verdict.
