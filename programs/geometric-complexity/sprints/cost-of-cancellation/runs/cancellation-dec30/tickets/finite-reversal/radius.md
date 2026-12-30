# Smaller price boxes for the strict comparison test

**Author candidate.** In [the same model](wall.md) with $`G=O(D\log D)`$, a box of radius $`\lfloor n^{1/2+\eta}\rfloor`$ for **any fixed** $`0\lt\eta\le 1/2`$ already suffices for $`\Omega_\eta(D\log D)`$ strict reversals on each prescribed edge, including the edge from the all-zero to the all-one word. As before this holds on a constant fraction of the pairs of a fixed list of centers. The leading constant is smaller than in the larger-box result. On walls whose endpoints have $`\Omega(n)`$ common zeros, **any fixed positive power** suffices. Neither bound is asserted sharp.

We use a smaller set of orders, independent of the grouped construction in [the larger-box proof](wall.md#input-from-the-finite-counting-argument). To handle complements we need a bound on a quadratic form over signed differences of two binary words. Bounding each coefficient separately would lose a factor of order $`\sqrt n`$ here.

## Orders with a shared maximum

Take $`t=km`$, $`b=2t`$ and $`m\ge2`$. Of $`b`$ coordinates, $`t`$ are selectors $`y_i`$ and the others are payloads $`x_{ja}`$ in $`k`$ groups of size $`m`$. Put $`u=\sum_i y_i`$, $`A_j=\sum_a x_{ja}`$, $`P=m^2+1`$. For every selector and group independently permute $`1,\ldots,m`$ as ranks $`\rho_{ija}`$. On a real vector $`w=(y,x)`$ put

```math
Q(w)=-Pu^2+\sum_j A_j^2-m\sum_{j\lt l} A_j A_l
        -\sum_{i,j,a}(2\rho_{ija}-1)y_i x_{ja}.                \qquad (1)
```

On ternary vectors put $`V(w)=Q(w)+2P u_+`$, where $`u_+`$ counts strictly positive selector entries. For a binary vector this has maximum $`P`$. Indeed the payload-only part is at most $`m^2`$. It is convex separately in each $`A_j\in[0,m]`$, so it suffices to check corners with $`l`$ full groups, giving $`m^2(l-m\binom l2)\le m^2`$. If $`u\ne1`$, the selector contribution $`P(2u-u^2)`$ is nonpositive, and the selector-payload term is nonpositive as well. For $`u=1`$, in each group the sum of the odd ranks used is at least $`A_j^2`$, with equality precisely for prefixes. Two nonempty groups pay a further strict penalty. All choices of selector and one group prefix therefore win, including the empty prefix.

There are $`(m!)^{tk}`$ arrays. For an ordered pair of distinct arrays an appropriate binary prefix witness gives $`V=P`$ for the first and $`V'\le P-2`$ for the second. This uses the same prefix fact as the [single split](../thin-cells/reflection.md#single-split-at-quadratic-radius).

## A simultaneous signed bound

Assume $`m\le\sqrt b`$. For at least half of all arrays we claim that for **every** $`w\in\{-1,0,1\}^b`$, with $`p`$ positive and $`q`$ negative entries,

```math
V(w)\le P+400m\lceil\sqrt b\rceil q.                           \qquad (2)
```

First fix $`w`$, put $`d=p+q`$, and draw each row independently and uniformly. The mean odd rank is $`m`$, so

```math
\begin{aligned}
\mathbb E Q(w)
 &= -\tfrac m2(p-q)^2-(P-m/2)u^2+(1+m/2)\sum_j A_j^2\\[0pt]
 &\le -\tfrac m2(p-q)^2+m^2 d .
\end{aligned}
```

Here $`\sum_j A_j^2\le md`$. Reveal ranks only at positions with nonzero selector and nonzero payload, at most $`d^2`$ revelations. The conditional expectation of $`Q`$ changes by at most $`4m`$ at a step. Indeed interchanging two possible next ranks gives a bijection between completions by swapping their positions, changing at most two summands, each by at most $`2m`$. This also works if the other position is never exposed. For $`d\gt0`$ the upper-tail probability at $`12md\sqrt b`$ is at most $`\exp(-144b/32)`$. To see this directly, a conditionally mean-zero increment in $`[-4m,4m]`$ has conditional exponential moment at argument $`\theta`$ bounded by $`\cosh(4m\theta)\le e^{8m^2\theta^2}`$ by the chord and the power series. Multiply the bounds by conditioning and optimize the exponential Markov bound. A union bound over $`3^b`$ words costs less than half, and $`d=0`$ is automatic. Including the linear reward $`2Pu_+\le3m^2 d`$, the retained arrays satisfy

```math
V(w)\le -\tfrac m2(p-q)^2+16m\sqrt b\,(p+q).                  \qquad (3)
```

If $`p\le2q`$, (3) costs at most $`48m\sqrt b\,q`$. If $`p\gt 2q`$ and $`p\ge192\sqrt b`$, (3) is nonpositive since it is bounded above by $`-mp^2/8+24m\sqrt b\,p`$.

For $`p\lt192\sqrt b`$ we need a bound with no loss on a binary word. Keep all positive payloads and one positive selector if present. Their binary score is at most $`P`$. The full selector contribution is at most $`P\mathbf 1_{\{u_+\gt0\}}+2Pq`$, since $`2u-u^2\le1`$ and the case of no positive selector is nonpositive. The remaining positive selectors only decrease the terms against positive payloads. Among negative coordinates, after accounting for the selector square, only the within-group squares can help, by at most $`mq`$. Interactions of opposite signs outside the selector square cost at most $`2mpq`$, by (1). Thus

```math
V(w)\le P+(2P+m+2mp)q\le P+400m\lceil\sqrt b\rceil q.
```

This finishes (2). Random permutations serve only to count a large deterministic family. The circuit is the same for all its members.

## A price with two complementary winners

Use $`2b+1`$ physical bits $`z,T,s`$, where $`z,T`$ have length $`b`$ and $`s`$ is one bit. Write $`\lambda=400m\lceil\sqrt b\rceil`$ and $`H=3P+1`$. Take the score

```math
\begin{aligned}
W={}&3\left[ Q(z-T)
     +2P\sum_{i\ \mathrm{selector}}(s-T_i)(z_i-T_i)
     -\lambda\sum_{i=1}^b(z_i-s)(z_i-T_i)\right]\\[0pt]
 &-H\left[(s-T_1)^2+\sum_{i=1}^{b-1}(T_i-T_{i+1})^2\right].
\end{aligned}                                                   \qquad (4)
```

Indeed let $`w=(2s-1)(z-T)`$. The reward product is one precisely at a positive entry of $`w`$, zero otherwise. The penalty product is one precisely at a negative entry. As $`Q`$ is homogeneous quadratic, the bracket on the first line is $`V(w)-\lambda q\le P`$ by (2). Any disagreement on the path $`s,T_1,\ldots,T_b`$ therefore gives score at most $`-1`$. When all path bits agree, $`w`$ is nonpositive and $`V(w)\le mq`$ by the within-group square bound. Thus $`W=0`$ exactly when **every** bit agrees, with strict loss otherwise.

At $`s=1,T=0`$ the score is $`3V(z)-H`$. The prefix witness scores $`-1`$ at the first center and at most $`-7`$ at the second. The reflected price evaluates to at least five there. Every center has the same two actual winners. In particular no assertion about winners of an arbitrary real rescaling is used.

## An arbitrary prescribed pair

Partition the positions by their ordered pair of endpoint bits. One class has at least $`\lfloor n/4\rfloor`$ positions. Use $`2b+1`$ of these positions for (4) **without any complementation**.

* On a class of type $`01`$ or $`10`$ keep both winners of (4). Make all remaining unequal positions follow $`s`$ or its complement as needed, by appending a path of equality penalties of weight one starting at $`s`$, orienting the new bits individually. Pin the remaining common bits to their prescribed values by subtracting one per discrepancy.
* On a class of type $`00`$ add $`-T_1`$ to keep only the all-zero winner. On a class of type $`11`$ add $`-(1-s)`$ to keep only the all-one winner. Both terms vanish in the prefix test mode $`s=1,T=0`$. Pin unused common bits as above. Put all unequal bits on a separate path with unit equality penalties after orienting the bits to agree at each endpoint. Its two uniform choices recover exactly the prescribed pair since at least one bit differs.

Each added penalty is nonpositive and can simultaneously vanish at every required prefix witness. Dropping fixed constants to obtain prices preserves the second differences. In particular all ordered reflections continue to give a gap at least five.

Every coefficient in (4) after substituting bit squares is bounded in magnitude by $`2000m\lceil\sqrt b\rceil`$, including the added penalties. To check this, in $`Q(z-T)`$ the largest coefficient is at most $`2P`$ since different coordinate pairs stay separate. The selector reward adds at most $`2P`$ per entry and the diagonal penalty at most $`\lambda`$. Each coefficient from the squared path costs at most $`2H`$, and each additional path or pin contributes at most four in total to any coefficient. Use $`P\le 2m\lceil\sqrt b\rceil`$. With reflections a sufficient radius is $`6000m\lceil\sqrt b\rceil`$.

Take $`m=\lfloor n^\eta/2^{14}\rfloor`$, $`k=\lfloor(\lfloor n/4\rfloor-1)/(4m)\rfloor`$, so $`b=2km\sim n/8`$ and $`m\le\sqrt b`$ for large $`n`$. The radius fits $`\lfloor n^{1/2+\eta}\rfloor`$. At least half the arrays give distinct centers, so the count satisfies

```math
\log_2 N\ge tk\log_2(m!)-1
=(\eta/256-o(1))D\log_2 D .
```

The [record lemma](records.md) in actual price dimension $`D`$ loses $`O(D\log\log(4n))`$ bits and proves the asserted reversals.

## Still smaller radius for common zeros

With $`\Omega(n)`$ common zeros use $`b+1`$ such positions for $`z,s`$. Here we can dispense with the ternary extension. Take **all** arrays and use

```math
3\left[Q(z)+2Ps\sum_{i\ \mathrm{selector}} z_i
     -(m+1)(1-s)\sum_i z_i\right]-Hs.                         \qquad (5)
```

For $`s=0`$ only $`z=0`$ wins since $`Q(z)\le m\sum z_i`$. At $`s=1`$ the same prefix tests have scores $`-1`$ and at most $`-7`$. Pin the other common bits and give the unequal bits the separate equality path. The center and reflection coefficients are at most $`100m^2`$ including these additions, by expanding (5). For any fixed $`0\lt\delta\le1`$, take $`m=\lfloor n^{\delta/2}/16\rfloor`$ and fit $`k`$ groups with $`b=2km=\Theta(n)`$. Radius $`\lfloor n^\delta\rfloor`$ suffices for the same order of reversal count. Larger boxes inherit it.

At subpolynomial radius $`R=n^{o(1)}`$, even the entire grid has $`\log_2((2R+1)^D)=o(D\log D)`$. A proof requiring this much entropy from **distinct** centers must fail there. This is a limitation of the counting argument. It gives no small circuit for the target and does not bound the maximum number of strict reversals possible on a single pair.
