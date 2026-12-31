# A lower bound on the negative rows needed for one certificate

**PARTITION · adverse test of [the flag bound](flag.md) at `d4c9a3ce842877664036ec14304cceef430820ff`.** The [unrestricted question](../../../../SPRINT.md) stays open. There is an obstruction even when a partition may be chosen separately for each cell after seeing all prices and pivots.

Use the same real lifts with $a$ inequalities on $Q$, $b$ on $`R=C_n+Q`$, in dimension $`D=n(n+1)/2`$. A useful group has at least one locally certified pivot. In a cell only one pivot per group can enter the proposed count. The following two results concern the same standard stress test, an independent common addition by segments.

1. With the negative intervals supplied separately and sufficiently many directions in general position, **at most one group is useful at a cell**. This holds at every choice of prices, with arbitrary terminal optimizers and even after replacing the entire positive lift.
2. After **arbitrary replacement of both lifts** for the same bodies, the second argument below forces more than $`D/128`$ negative inequalities in each useful group at almost all members of a finite family of initial prices, under the indicated size bound. Every price exposes the same initial selector face. All further choices are free. The exceptional price cells may depend on the replacement. A proof selecting such an exception, or optimizing over bodies first, escapes this obstruction.

## Why a certificate needs a boundary

Take full-dimensional $Q$. At any step, a locally certified pivot $r$ requires **every** preimage of every point in $`c+Q_v`$ to have row $r$ tight for each surviving target word point $c$, by the definition of the support tables. Forced tightness of all preimages need not pass to mixtures of those word points.

Fix such a $c$. If $`Q_v`$ contains a point $u$ interior to $Q$, then $`c+u`$ is interior to $R$, since $`c+Q\subseteq R`$. There is a positive lift point over some $z$ with strict slack in row $r$, by its being a pivot. Extend the segment from $z$ through $`c+u`$ slightly inside $R$, and lift the new endpoint. A proper mixture of the two lift points gives positive slack over $`c+u`$, a contradiction. Therefore $`Q_v`$ is contained in the boundary of $Q$. It is convex and nonempty. A supporting hyperplane at a relative interior point of $`Q_v`$ now gives a **single nonzero** price whose maximizing face contains $`Q_v`$.

This necessary condition also applies if the group tries to certify forced zeros on just one surviving word for each relevant row.

## An adversary for the disjoint charge

Suppose $Q$ has the summand $`Z=\sum_{j=1}^M[0,g_j]`$, with $`M\ge2D`$ and any $D$ directions independent. In the independent interval presentation, a group touching at most $`M-D`$ interval factors leaves at least $D$ independent directions free in $`Q_v`$. Fix all other variables at the chosen negative preimage and vary these intervals. This gives interior in $Q$. A useful group must touch **more than half** of the interval factors. More precisely, it must fix their endpoint slacks, since just including a slack that is positive at the chosen preimage imposes nothing. Each interval has at most one zero endpoint slack. Two disjoint groups cannot both do this at the same preimage. Even if several terminal preimages were allowed at a cell, this conclusion uses the common interval endpoint when it is forced. With arbitrary different endpoints there would still be at most three groups by counting the $`2M`$ interval rows.

This applies to every starting pair and every replacement made before the independent addition. It survives arbitrary positive redesign and any redesign of the part of the negative lift separate from these intervals. The physical comparison is the [product of segments test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/partition.md#6-adverse-controls-and-interpretation) at `a4ac09f91123b776256b82e65c977517b6daade1` and the [common segment padding](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/translation-arrays/transfer.md#preserving-a-genuine-pair) at `1a351a905e2cc783707f3089bcd54dc0a927d95c`. Count the extra $`4M`$ inequalities on top of the entire old cost $s$ in that control. At $`M=2D`$ the increment is at most $`8s`$ since a full-dimensional positive image needs at least $D$ inequalities. This tests a purported implication for arbitrary comparable-cost presentations. It gives no cheap initial pair.

## When the negative lift is also replaced

Here only the summand in the **image** matters. Fix a lift of $Q$ with $a$ inequalities. Suppose a list of initial prices has $L_0$ distinct strict sign vectors on the $M$ segment directions. Take one cell per vector. For any $k$ the number of those sign vectors that could permit even one useful group with at most $k$ negative rows satisfies

```math
             \#\mathrm{exceptions}\le
             2^{D-1}\sum_{j=0}^k\binom aj .                           \qquad (4)
```

Indeed list just the indices of negative slacks actually set to zero inside a group. Each fixed list defines a single restricted negative image $X$ independent of the prices and other choices. For a useful group $X$ contains the terminal optimizer and lies in a proper face of $Q$ by the boundary argument. Choose one nonzero supporting price $w$ there, common to all uses of this same list.

Any terminal optimizer also maximizes the initial price. In every decomposition into the segments and the remainder, each component maximizes both that initial price and $w$, by additivity of the deficits. The initial signs must agree with $w$ wherever $`w\cdot g_j\ne0`$. At most $`D-1`$ readings of $w$ vanish by independence. Thus one list accounts for at most $`2^{D-1}`$ sign vectors. This proves (4), even with ties for $w$, arbitrary representations of the initial prices within each sign cell and arbitrary choices of preimages. There is no list of partitions in this argument.

## Enough distinct prices on the same selector face

Here is the scale of (4) in the segment test. Let $`p=t=m=\lfloor n/3\rfloor`$, take an integer $`L\to\infty`$ with $`L=o(n)`$, and put $`M=\binom n2(L-1)`$. Use any fixed choice of the $p$ selector labels. The following sign comparison works for all choices of selectors in the same test.

Consider the $`L^{d}`$ possible initial price cells with $`d=\binom p2`$. Give each selector single price one, each spare single price minus one and each selector pair $i,j$ price

```math
            -2-(u_{ij}+1/2)/L,\qquad u_{ij}\in\{0,\ldots,L-1\}.
```

Other coefficients vanish. Exactly one selector and no spares maximize, since $l$ selected bits give at most $`l-2\binom l2`$ before the spare penalty. To see the sign diversity, consider the following readings for every unordered pair of labels and $`1\le k\lt L`$, writing $`w_i,w_{ij}`$ for price coordinates.

```math
                  w_{ij}+(2+k/L)(w_i+w_j)/2 .
```

On a selector pair their signs determine $`u_{ij}`$ and have absolute margin at least $`1/(2L)`$. General position can be imposed on the representing directions while preserving all these finitely many strict signs. For instance perturb them by a common scalar times distinct Vandermonde columns of height $D$. Each $D$-rowed determinant has nonzero leading coefficient, so finitely many scalar values are excluded. Avoid also zeros on every listed nonzero price, which can equivalently be done by a further sufficiently small generic perturbation. The directions are fixed before the lift choices. Within the target face's exposing cone, there is a relative neighborhood of each test retaining its sign vector. Thus generic refinements in the flag argument are still allowed.

Take $`a\le KDL`$ for any fixed $`K\ge1`$, $`k=\lfloor D/128\rfloor`$. For large $n$, $`d\ge D/32`$ and $`k\ge D/256`$. Weighting the binomial expansion by $`(k/a)^j`$ gives $`\sum_{j\le k}\binom aj\le(\mathrm e a/k)^k`$ since $`a\ge D`$. The exceptional fraction is therefore at most

```math
  2^{D-1}(256\mathrm e K L)^{D/128}\,L^{-D/32}
  \ \le\ L^{-D/64}
```

eventually. In every other initial price cell, each useful group needs more than $`D/128`$ negative rows. Even a new disjoint partition per cell can keep at most $`128a/D=O(L)=o(m)`$ pivots there. This is uniform in **all** continuations, arrays, terminal points and tree choices. Since the bound concerns the first price alone, the array from [the flag proof](flag.md) can be used at the same time. Different lifts may have different exceptional sets.

For the cost comparison on a hypothetical sequence $`s=o(D^{3/2})`$ set $`L=\lceil s/D\rceil+2`$. The [reviewed counting estimate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`s/D\to\infty`$. Hence $`L=o(n)`$, $`s+4M\le5s+8D`$, and (4) applies to every replacement of total cost $`O(s)`$ for the padded bodies. In fact the replacement bound permits the new lift to be much smaller. The estimate shows why a positive fraction of independent obligations cannot be assigned to disjoint groups uniformly in the supplied presentations or in arbitrary generic starting prices after redesign. The ranks themselves are still present. A different test would have to use the constraints connecting groups, select exceptional starts or justify a choice of bodies before charging.

## Checks and attribution

[Boundary.lean](Boundary.lean) verifies positivity in the interior mixture, the endpoint rule, the signature count given agreement off the zeros and the disjoint cost bound. All four declarations used only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and trust zero. [boundary.py](boundary.py) checked 20,480 selector scores and 388 binomial estimates. In a four-dimensional chart with three pair penalties and a homogeneous coordinate it checked all 126 minors, 64 sign cells and 168 oriented boundary normals. The largest overlap was eight. The face argument, genericity, counting application and asymptotics are hand derivations.

[Alexeev, Cahill and Mixon, v2, Lemma 2](https://arxiv.org/pdf/1110.3548v2#page=5) ([journal](https://doi.org/10.1007/s00041-012-9235-4)) record the classical Vandermonde property. The sign argument uses only the elementary determinant and segment endpoint rules. The related [polygon test](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` concerns net removal after padding. Here the necessary condition is that a specified subset of negative rows already forces boundary membership in the image. The local citation and reference check under both identifiers for Alexeev et al. found 40 incoming and no outgoing S2AG records on the snapshot described in [the flag note](flag.md#coverage). Priority and independent review remain open.
