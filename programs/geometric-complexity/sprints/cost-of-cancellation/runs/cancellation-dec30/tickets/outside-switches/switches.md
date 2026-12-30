# A common comparison price that forces switching losses

**COVER · author candidate.** [Outside words](../../reports/2026-12-30-112327-outside-words.md) at `e7a2d40a01d6135bdf73a3013000ccd4b8fa2be4` counts directions missed by a benchmark and words at a shared projected point. [Mixed reassignment](../mixed-reassignment/packing.md) at `1be4f3e4f18aa8366245f73560a042db9d882cdc` tests a shared translating optimizer. Here each outside primary price gets its own entire negative face. The test prices the best possible choice from that face after changing the outside price.

## 1. Model and comparison

Take any nonempty real polytopes $`C_n+Q=R`$ in $`D=n(n+1)/2`$ coordinates, with $`C_n`$ the hull of binary words $`p(x)`$ displaying singles and all distinct pair products. Count only $`b\ge1`$ inequalities of one real lift of $R$. Equations are free, affine output and unbounded fibers allowed. Equivalently fix one exact table

```math
h_R(W)-W\cdot(p+v)=f_W Z(p+v),\qquad f_W,Z(p+v)\ge0 \qquad (1)
```

of width $b$ on all real prices $W$, all target words $p$ and all $`v\in Q`$, with one column per distinct sum. Indeed optimal LP multipliers give the rows and one feasible preimage per point gives the columns. Conversely use the facet rows in the affine hull of $R$ and impose the corresponding slack equations with one nonnegative auxiliary vector. This projects inside $R$ and contains every vertex by (1).

Write $`F_X(a)`$ for all maximizers on $X$ at price $a$. At a new price $W$ the negative loss for keeping an old optimizer is

```math
\ell_Q(a,W)=h_Q(W)-h_{F_Q(a)}(W)\ge0. \qquad (2)
```

It uses the **best** old optimizer. For every $`v\in F_{F_Q(a)}(W)`$ and **one** common target winner $`p_*`$ at $W$, the actual slack at $`p_*+v`$ in (1) equals (2). There is no target loss. One can use any such $`p_*`$ across the entire comparison.

Split the bits into $s$ outside and $f$ free. A primary $a$ can use all outside singles and pairs. A comparison can also use arbitrary outside singles and pairs $w$, called the reset. In particular $w=0$ will compare the projected faces from the outside-words test directly.

## 2. The price family

Use positive integers $`t,g,r,L`$ with $`gt\le f`$ and $`r+tL+\lceil\log_2 g\rceil\le s`$. Arrange $gt$ free bits as $g$ groups of size $t$, denoted $`y_{ji}`$. Among the outside labels reserve $r$ selectors $`S_\lambda`$, $t$ banks of $L$ digits $`X_{iu}`$, and a binary label identifying one of the $g$ groups. Write

```math
N=gr,\qquad P=Nt,\qquad d_i(X)=\sum_{u=0}^{L-1} 2^u X_{iu}.
```

An array $A$ has $P$ independently chosen integer entries $`0\le A_{j\lambda i}\lt 2^L`$. At cell $`e=(j,\lambda)`$ the outside cylinder fixes the group label to $j$, the selectors to the unit vector at $`\lambda`$, and $`d_i(X)=A_{j\lambda i}`$ for all $i$. The other bits are unrestricted. The cylinders are disjoint. Allow **any** primary $`a_e`$ whose entire set of winning outside words on the target lies inside this cylinder. Each completion can be exposed separately, ties are allowed, and each cell's choice of primary can be different. There is no unary sign assumption.

Use the one crossing price $`z_A`$ with score

```math
\sum_{j=1}^g\sum_{i=1}^t y_{ji} \left(d_i(X)-\sum_{\lambda=1}^r A_{j\lambda i} S_\lambda\right). \qquad (3)
```

For $`W=w+z_A`$, every target primary face in cell $e$ still has a full free group $j$ after maximizing $W$ inside it. Indeed all its outside words give coefficient zero on every bit of that group. No tie-breaking convention on any of the other bits is required. The table still includes all internal and crossing prices. Section 5 also treats backgrounds on every coordinate.

## 3. Loss theorem

Use $`k_*,\rho`$ from [Absolute lengths](lengths.md) at `60aa5369ab11ae0285ba7e5330ab0ac05d0b087a`. Thus $`k_*=O(\log^2(b+2))`$ and $`\rho=1/(4 b^2 m^4 t^3)`$ with $m$ least positive such that $`(3/2)^m\gt b+1`$. Assume $`t\gt k_*`$. Put

```math
\epsilon=\frac{1}{64 b^3 P\,2^L},\qquad \Delta=\frac{\rho\epsilon}{2}. \qquad (4)
```

For each $`1\le h\le N`$, the fraction of arrays for which **some** reset, some $h$ cells $E$ and some allowed primaries there have total loss at most $`\Delta`$ obeys

```math
\Pr_A\left[\exists\,w,E,(a_e)_{e\in E}:\ |E|=h,\ \sum_{e\in E} \ell_Q(a_e,w+z_A)\le\Delta\right] \le 2^{\,2b-h(t-k_*)L}. \qquad (5)
```

In particular one array works against **every** reset and every choice of primaries. At each reset at most $`\lfloor 2b/((t-k_*)L)\rfloor`$ cells can even individually admit loss at most $`\Delta/N`$. If that bound is at least $N$ the conclusion is vacuous. With a menu of $q$ resets chosen after the array, multiply the exceptional count by at most $q$ by union, even when each cell chooses its own menu member.

For **zero** loss replace $2b$ in (5) by $b$ and $`k_*`$ by the smaller exact dimension loss $`k=O(\log(b+2)\log\log(b+4))`$ of [Absolute lengths, Section 3](lengths.md), assuming $`t\gt k`$. Different claims may choose different arrays. The estimates also give simultaneous versions by adding the exceptional fractions.

When $w=0$, write $`H(a)`$ for projection of $`F_Q(a)`$ onto free singles and crossings, and $`H(0)`$ for that projection of $Q$. Then (2) is exactly $`h_{H(0)}(z_A)-h_{H(a)}(z_A)`$. Thus at the forced array for all but the exceptional cells **every** optimizer in that outside face loses at the same projected price. For a nonzero reset the outside coordinates of the old optimizers also count.

## 4. Why different faces can be tested together

First allow a general comparison $`W=c+w+z_A`$ with a fixed common price $c$ on all coordinates. A cell is eligible for the loss proof if maximizing $W$ on its target primary face retains some full group $j$ with a fixed assignment of all other bits. This holds automatically for $c=0$ by (3). Otherwise apply (5) only among eligible cells.

**Refine inside a cell.** Refine the primary price by $W$, then by unary prices fixing a retained assignment of the other bits. Target and negative refinements are simultaneous, using small successive positive steps. The target now has that precise subcube as its generating words. Within the relatively open cone exposing it, perturb generically while keeping negative winners inside the last negative face. This is possible since all outside vertices of that face lose strictly at the old price. Avoid the finitely many negative vertex-tie hyperplanes which do not contain the whole cone. For the resulting negative face $`T_e`$ we obtain

```math
T_e\subseteq F_{F_Q(a_e)}(W),\qquad \mathrm{span}(T_e-T_e)\subseteq \mathrm{span}(B_e-B_e), \qquad (6)
```

where $`B_e`$ is the target subcube hull in all product coordinates. Indeed differences between tied negative vertices annihilate the span of the normal cone, which is the orthogonal complement of the target face directions. No lower bound on the perturbation radius is used.

Consequently a difference $`v-v'`$ in $`T_e`$ has zero outside coordinates including **all outside pairs**. On the free singles it varies only in group $j$, by some vector $`u_e`$. Its changes on crossings there are $`u_{ei}`$ times the fixed outside word. This leaves the free pair changes intact. For any other $`W'=c+w'+z_{A'}`$ one has the exact reading

```math
-(W'-W)\cdot(v-v')=(A'_e-A_e)\cdot u_e. \qquad (7)
```

Only the coefficients on the selector crossings change in (3). All outside price changes vanish on the difference, without any bound on their size. The common background cancels as well.

**Use one row of actual payments.** For every alleged array in (5) select one witnessing reset and set of cells with their primaries. In every such cell (6) and the length bound supply a subspace $`U_e`$ on group singles of dimension at least $`t-k_*`$. Form $`V_A=\bigoplus_{e\in E} U_e`$ in array coordinates, zero elsewhere. Its dimension is at least $`h(t-k_*)`$. For any $`\xi\in V_A`$ with $`\|\xi\|_\infty\le1`$, choose $`v_e,v'_e\in T_e`$ realizing the change $`\rho\xi_e`$ on group singles. Use the signed vector

```math
u=\frac1\rho\sum_{e\in E} \big(Z(p_*+v_e)-Z(p_*+v'_e)\big).
```

By (1) and (7), $`(f_{W'}-f_W)u=(A'-A)\cdot\xi`$ against every other selected row. The own-row absolute payment satisfies

```math
\|\mathrm{diag}(f_W)u\|_1 \le \frac{2}{\rho}\sum_{e\in E}\ell_Q(a_e,W) \le\epsilon . \qquad (8)
```

Indeed each of the two columns pays exactly the same loss in nonnegative payments. We sum first in the **same** $b$ slots. Even if columns coincide, or payments from many cells cancel, the crossed readings and the upper bound both hold. Apply [the payment lemma, Section 2](payment.md) at `1415d9c4e7ce4c8dc306f0ffad92054c8a200e6c` to obtain (5). With zero loss use the exact dimension test and any positive realization scales within the direction spaces. Such scales exist because the difference bodies contain relative neighborhoods of zero. Each term pays zero, so the scales can vary.

The same proof applies to any other exact representation, with the family fixed before selecting a witnessing array for that representation. It permits arbitrary real nonuniform choices and makes no assumption about a negative lift, computation, randomness or bit budget. All guarantees are exact worst-case implications. Fractions refer only to counting arrays.

## 5. Cost in the same factor slots

The payment argument has a version requiring no hypothesis of small loss. For the fixed table choose an arbitrary common background $c$. For all but a fraction $`2^{2b-dL}`$ of arrays, **at every reset** the following holds. No $d$-dimensional subspace of array changes can have every unit maximum-norm input $`\xi`$ realized by a signed $u$ satisfying

```math
(f_{W'}-f_W)u=(A'-A)\cdot\xi\ \text{for every array and reset }(A',w'), \qquad \|\mathrm{diag}(f_W)u\|_1\le\epsilon. \qquad (9)
```

This follows immediately by selecting one witness per failing array in the payment lemma. It even allows nonlinear choices, arbitrary additions from the common kernel, and compensations across cells. There is no eligibility requirement in (9).

For instance choose in every cell an arbitrary price exposing a target subcube with the designated group free and the other bits fixed consistently with the cylinder. Take a generic refinement as in (6) preserving this subcube. The resulting negative face need not optimize the comparison, so this example works for **any** background and any reset. On a direction space $`U_e`$ of dimension at least $t-k$ choose a linear map to signed column changes by realizing one basis of group changes by scaled negative differences as in (7), adding the same $`p_*`$ to both endpoints. Extend by linearity and sum over the cells to get $J$ on $`\bigoplus_e U_e`$. The crossed identities hold even for a different choice of these maps at each reset. Every map with those identities has the following property.

* At some array, uniformly over the choices at that array, at most $`\lfloor 2b/L\rfloor`$ singular values of $`\mathrm{diag}(f_W)J`$ are at most $`\epsilon/\sqrt{bP}`$, counting the domain nullity. Otherwise their right singular space supplies (9) since $`\|\xi\|_2\le\sqrt P`$ and sum norm on the output is at most $`\sqrt b`$ times Euclidean norm.
* Separately, using the zero-payment version, at some array the kernel dimension is at most $`\lfloor b/L\rfloor`$. Thus at least $`N(t-k)-\lfloor b/L\rfloor`$ independent changes in actual factor payments are needed there. When using only the designated crossings and outside resets without a background, these changes each sum to zero since the designated group has zero coefficient there.

In particular compensating switches through the same slots is allowed before the rank or norm is measured. Diagonal rescaling of a row factor and inverse rescaling of its column coordinate preserve each payment. Splitting a term into proportional copies with the same column preserves the sum norm on the copied changes. The Euclidean corollary uses the actual new width. Nothing charges a separate copy of an inequality per outside word.

There is also room for **array-dependent** background changes. Let the comparison range over $`W=c+w+z_A+q_A`$ with arbitrary $`q_A`$ in a fixed $a$-dimensional price space. In the linear construction above, intersect the domain with the kernel of the $a$ readings of the summed geometric differences against a basis of that price space. This costs at most $a$ dimensions. On the kernel all crossed identities hold, including for arbitrary other $`q_{A'}`$. Thus the rank conclusion loses at most $a$ and the small-singular-value conclusion applies on that kernel. It need not preserve (2) with small loss.

For example even if **all** free singles, all free pairs and every crossing other than the $P$ selector crossings in (3) are changed independently at each array, we may debit

```math
a=f(f+1)/2+fs-P.
```

With $`f=\lfloor s/10\rfloor`$, $`r=\lfloor 3s/4\rfloor`$, $`g=\lfloor f/t\rfloor`$, $`t=2(k+1)`$ and $`L=\lfloor s/(8t)\rfloor`$, at counting cost $`P\sim 0.75fs`$, $`a\sim0.30fs`$, $`N(t-k)\ge P/2`$ and $`b/L=o(P)`$. A positive constant times $D$ independent payments remain. This stronger price latitude concerns signed payments, since general internal prices can destroy the full free group needed for a loss comparison.

## 6. Scale and first gap

Let $`f,s=\Theta(n)`$ and consider $`b\le n^3`$ since larger costs already reach the stretch target. For (5) take $`t=2(k_*+1)`$, $`g=\lfloor f/t\rfloor`$, $`r=\lfloor s/3\rfloor`$ and $`L=\lfloor s/(3t)\rfloor`$. We have $`P=\Theta(D)`$, $`N=\Theta(D/t)`$ and $`(t-k_*)L=\Theta(n)`$. The special prices use $L$ bits per coded entry, without any height restriction on general rows or lifts.

* At $`b=O(D\log D)`$ some array has only $`O(n\log n)`$ cells eligible for loss at most $`\Delta/N`$ per reset. This is $`o(N)`$ even with $`t=O(\log^2 n)`$. Any menu covering every cell at that tolerance needs $`\Omega(n/\log^3 n)`$ resets. The tolerance can be exponentially small in $L$.
* Instead choose $`L=\lceil K\log_2 n\rceil`$ for a sufficiently large constant $K$ depending on the counting constant and desired exceptional fraction. The fraction can be any fixed positive constant and the guaranteed losses are then inverse polynomial in $n$. For both choices all remaining outside bits can be correlated by arbitrary pair prices.
* With the longer banks, **if** each array admits one reset with even a fixed positive fraction of its cells having loss at most $`\Delta/N`$, (5) forces $`b=\Omega(D^{3/2}/\log^2 D)`$. The same follows if only a fraction $`2^{-o(PL)}`$ of arrays so qualify. Exact retention on that many arrays gives $`\Omega(D^{3/2}/(\log D\log\log D))`$ by taking $`t=2(k+1)`$ instead. With $q$ resets covering the fraction, the elementary menu deduction divides these bounds by $q$.

The first missing implication is a lower bound on the cost of **having to switch**. Small positive width alone has not supplied any of the stated retention premises, nor an argument that repeated independent changes in (9) require new slots. A single row forces order $D$ slots here. Adding these charges over rows is unjustified. For any removal leading to a residual identity $`C_n+Q_0=R_0`$ with a supplied positive budget $`b_0`$, the test uses $`b_0`$ in every bound including the length and precision parameters. It gives no comparison between $`b_0`$ and $b$ by itself.
