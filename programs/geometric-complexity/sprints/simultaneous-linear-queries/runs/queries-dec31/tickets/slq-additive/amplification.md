# How much additive dimension would suffice?

**TENSOR · author reduction.** A bound for *arbitrary* sparse decoder arrays, without any assumed dictionary, would settle either remaining lower target. Conversely, a violation by an unbounded factor, even with only a partial additive quotient, would refute that target. The two implications use the same cubic cap. Neither lower bound is proved here.

Fix an integer $`u\ge2`$, $`K=u^4`$ and $`\mathcal A=\{0,\ldots,K-1\}^u`$. Choose arbitrary real $`L\times u`$ matrices $`B_a`$ with $`L\le u^3`$ and at most $s$ nonzero rows in each. Write

```math
 V=\sum_{a\in\mathcal A}\mathrm{im}\, B_a,\qquad
 H=\sum_{a,b,a+b\in\mathcal A}\mathrm{im}\,(B_a+B_b-B_{a+b}),\qquad
 d=\dim(V/H).
```

Each sum denotes a subspace sum. All the choices may depend arbitrarily on the query. For the [full exact model](../../../../SPRINT.md), the following pairs of asymptotic statements are equivalent, with absolute constants and the right sides required uniformly over all such arrays.

| Lower bound on distinct scalar readings | Upper bound on surviving dimension |
|---|---|
| $`T(u)=\Omega(u^2/\log u)`$ | $`d=O(s\log u)`$ |
| $`T(u)=\Omega(u^{3/2})`$ | $`d=O(u s^{2/3})`$ |

The quantitative implication used below is

```math
 d\gt0,\quad k=\lceil3u^2/d\rceil \qquad\Longrightarrow\qquad
 T(ku)\le 6 k^3 s . \qquad (2)
```

In particular, retaining a fixed positive fraction of the additive dimension costs only constant factors in side length and list size to turn into full recovery.

## What the quotient measures

If $`[B_a]`$ denotes the map into $`V/H`$, then $`[B_0]=0`$ and $`[B_a]=\sum_i a_i[B_{e_i}]`$ by repeated legal addition. Thus $`d\le u^2`$. Dually define

```math
 E=\{M\in\mathbb R^{u\times u}:\ \exists c\in\mathbb R^L,\ \forall a,z,\space
 c^\top B_a z=a^\top M z\} .
```

Here and below $`z\in\mathbb R^u`$. A functional on $`V/H`$ extends from $V$ to a vector $c$ on the label space. Its values on $`B_{e_i}e_j`$ give precisely the entries of such an $M$. Conversely any such $c$ kills all defects. The correspondence is injective because the coordinate images generate the quotient. Hence $`\dim E=d`$. Choosing lifts on a basis makes $`c=c(M)`$ linear on $E$. The same dimension is the dimension of the additive functions in the span of the $L$ vector-valued row functions $`a\mapsto B_a(i,:)`$.

For an actual dictionary, $`c(W)`$ can be taken to be its readings on arbitrary data $W$, so $`d=u^2`$. Conversely $`d=u^2`$ gives an actual dictionary via the linear choice above. This proves the easy implication from either dimension estimate to the indicated lower bound. It also explains why counting defects without subtracting their span from the **used** space cannot suffice.

## A spanning lemma with no logarithmic loss

For every real $d$-dimensional subspace $`E\subseteq\mathbb R^{u\times u}`$ with $`d\gt0`$ there are $k$ pairs of matrices $`P_l,Q_l`$ of size $`u\times u`$ with entries in $`\{0,\ldots,u^2\}`$ such that

```math
              \sum_{l=1}^k P_l E Q_l^\top = \mathbb R^{u\times u}. \qquad (3)
```

No simultaneous invertibility is needed. The three parts of the proof handle coordinate spaces, arbitrary real coefficients and bounded integral transformations separately.

**Coordinate spaces.** Suppose $E$ is spanned by the matrix units in a set $S$ of $d$ positions. Work temporarily over a prime field of order $q$, with $u,S$ fixed and $q$ arbitrarily large. Take a pair $P,Q$ with columns $`p_i,q_j`$ drawn independently and uniformly. For a fixed nonzero $`u\times u`$ matrix $Z$ of rank $r$, annihilation of the transformed space is the event

```math
              p_i^\top Z q_j=0\qquad ((i,j)\in S).
```

For column $j$ set $`S_j=\{i:(i,j)\in S\}`$ and $`n_j=|S_j|`$. The vectors $`Z^\top p_i`$ are independent uniform samples from the same $r$-space. Let $`h_j`$ be the dimension they span on $`S_j`$. Conditional on $P$, the event has probability $`q^{-\sum_j h_j}`$ by independence of the columns of $Q$.

For one neighborhood of size $n$, the probability of rank $h$ is at most $`\binom nh q^{-(r-h)(n-h)}`$. Choose $h$ spanning positions, then condition on them and require all remaining vectors to lie in their span. Consequently the probability of an entire rank profile is at most

```math
          2^u q^{-\max_j (r-h_j)(n_j-h_j)}.
```

We use the most restrictive single neighborhood. No independence between overlapping neighborhoods has been assumed. Since $`h\le\min(r,n)`$ and $`r,n\le u`$,

```math
 4\big(uh+(r-h)(n-h)\big)-3rn
  =(r-2h)(n-2h)+2h(2u-r-n)
  \ \ge\ 0.
```

For the last inequality, assume $`r\le n`$ by symmetry and lower $u$ to $n$. The left side becomes $`(r-2h)^2+r(n-r)`$. Sum the inequality over the $u$ neighborhoods and use the maximum in place of the average. This gives

```math
 \sum_j h_j+\max_j (r-h_j)(n_j-h_j)\ge\frac{3rd}{4u}.
```

There are at most $`(u+1)^u`$ profiles. The probability that all $k$ independent pairs miss this $Z$ is at most $`C_u^k q^{-3krd/(4u)}`$ with $`C_u=2^u(u+1)^u`$. There are at most $`q^{2ur}`$ rank-$r$ matrices by factorizing each into two factors of inner dimension $r$. As $`3kd/(4u)\ge9u/4`$, the union over $`1\le r\le u`$ has probability at most $`C_u^k\sum_r q^{-ur/4}`$ with the sum over these positive ranks. This tends to zero. Some choice therefore has trivial annihilator. A nonzero maximal minor modulo $q$ lifts to a nonzero integer minor using ordinary representatives. This proves the spanning assertion for coordinate spaces over the reals, initially without a bound on entries.

**Passing to arbitrary real spaces.** Index rows and columns from zero. Order the coordinates by the distinct weights $`ui+j`$. Echelonize a basis of $E$ in that order, with leading entries one. Multiply row $i$ by $`t^{ui}`$ and column $j$ by $`t^j`$, and divide each basis vector by $t$ to the power of its own leading weight. As $`t\downarrow0`$ this basis converges to the $d$ pivot units. Use the pairs already found for those units. A nonzero spanning minor remains nonzero for all sufficiently small positive $t$. Absorb the two diagonal transformations into the pairs. The separate scalar divisions do not affect the span.

**Bounding the entries.** With the original real basis fixed, one spanning minor is now a nonzero polynomial in entries of all pairs. It has degree at most $`u^2`$ in each variable, since each of its $`u^2`$ columns is bilinear in a pair. Repeated univariate interpolation gives a nonvanishing evaluation on the grid $`\{0,\ldots,u^2\}`$ for each entry. This proves (3) without reducing any supplied real coefficient modulo a prime.

## A full dictionary with the original cap

Take a matrix of side $`U=ku`$ and split it into $`k^2`$ tiles $W$ of side $u$. By (3) there is a fixed linear choice

```math
 W=\sum_{l=1}^k P_l M_l(W) Q_l^\top,\qquad M_l(W)\in E .
```

Indeed, choose preimages on a basis and extend linearly. For each tile and $l$ store the $L$ scalars $`c(M_l(W))`$. These are linear measurements of the full data matrix. We spend $`k^3 L\le U^3`$ readings of storage, including any repetitions. There is no free access to raw entries.

Let $x$ be the length-$`u`$ query segment for a row tile, with integer entries below $`U^4`$. To evaluate its contribution in any direction $z$ on a column tile, use

```math
 x^\top W z=\sum_l (P_l^\top x)^\top M_l(W)(Q_l^\top z).
```

Each transformed query entry is nonnegative and less than $`u^3 U^4`$. Since $`k\le3u^2\le u^4`$ for $`u\ge2`$, this is below $`u^{24}=K^6`$. Expand $`P_l^\top x=\sum_{b=0}^5 K^b a_b`$ coordinatewise with $`a_b\in\mathcal A`$. For each digit read only the supported rows of $`B_{a_b}`$ in that copy. Use their coefficients on $`Q_l^\top z`$ and the weights $`K^b`$. The same readings work for **all** $z$. Summing over row tiles and assembling the column tiles gives (2) with at most $`6 k^3 s`$ distinct readings. All selections depend only on the query and fixed arrays.

Finally $`k\le4u^2/d`$ and $`\log(ku)\le5\log u`$. A general $`\Omega(U^2/\log U)`$ bound applied to (2) yields $`s=\Omega(u^2/(k\log u))=\Omega(d/\log u)`$. A general $`\Omega(U^{3/2})`$ bound yields $`s=\Omega((u/k)^{3/2})=\Omega((d/u)^{3/2})`$. This proves both reverse implications. The case $d=0$ is immediate.

## Comparison and scope

The spanning step is related to [Vrana and Zuiddam, Lemma 3.7 and its dual form on pp. 24–25](https://arxiv.org/pdf/2611.34664#page=24). For an irreducible finite group action their count is at most $`(\dim V/\dim E)(1+\ln\dim V)`$ translates. For example the signed row and column permutations act irreducibly over the reals, since sign averaging isolates any nonzero entry and permutations move it to every position. That estimate allows an extra logarithm. Equation (3) uses the freedom to take general two-sided maps and keeps the integer range small for the digit queries. The argument here is self-contained. Priority is open.

These are equivalences for the entire grid and arbitrary coefficients, including redundant kernels and ill-conditioned changes of representatives. They do not by themselves give the required dimension estimate. The remaining step is to control the number of independent additive functions in a span of sparse vector-valued functions, allowing cancellations across the full set of generators.

[Amplify.lean](Amplify.lean) checks the rank profile exponent against the whole rank census given the marginal bounds, and the six-digit size inequality. The axiom reports contain only `propext`, `Classical.choice` and `Quot.sound` in total. The probability calculation, spanning argument, quotient and simulation remain hand proofs.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Amplify.lean")
```
