# Exact winner payments can need exponentially many translation-only repairs

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · counterexample for a fixed dictionary.** In the [mixture model](../../../../MODEL.md), one can pay **every winning translation at every word** exactly and overpay the losers by arbitrarily little in relative terms, yet need $`2^{\Theta(D)}`$ additional translation-only factors for exact payment. In the same example **one** word-dependent factor suffices.

The signed obstruction is simultaneous. For each final dictionary within the stated budget, almost every corner of a designated set admits its own single signed combination passing **all** factors. Its translation average is the midpoint of the actual maximizing edge. Even adjoining factors with word dependence need not help if they are positive on too many of the designated losing columns.

## Quantifiers

Use $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`d=\binom k2`$, $`h=d-1`$ and $`D=n(n+1)/2`$. Take any exact starting solution with negative lift cost $a$ and width $b$ for all mixtures. For sufficiently large $n$, choose a single partition $`X,Y`$ of the sign cube $`\{-1,1\}^h`$ with both parts of size at least $`2^h/3`$. There is a new body of cost at most $`a+O(D)`$, independent of $`0\lt c\le1/8`$, and for each such $c$ a nonnegative dictionary $F$ of width $`b+O(D)`$ with these properties.

1. Every pure price factors. At every mixture a common nonnegative payment $V$ satisfies $`S\le V\le (1+8c)S`$ entrywise, with equality $`V=S`$ for **every** word paired with **any** winning vertex. All actual losses are retained.
2. With up to $`\lfloor 2^{h/4}\rfloor-O(h)`$ additional translation-only factors, even allowing every coefficient to change, exact payment fails at all but fewer than $`2^{4h/5}`$ of the mixtures indexed by $X$. More precisely the budget counts all nonzero restrictions of the final dictionary to a specified set of losing zero-word columns, including the original $`O(h)`$ such restrictions. At each of those failures one mass-one vector $z$ satisfies $`F_{\rm final}z\ge0`$ and $`S^\top z=-c/4`$, with zero translation pairing. This also works if the old input had enormous width.
3. There is an exact repair with $`2^{h+1}`$ additional translation-only factors. Alternatively one extra factor depending on the word within the new block pays the full continuum. Starting at a minimum gives the failing dictionary at total cost $`B(n)+O(D)`$, even though the required number of translation-only additions grows faster than the trivial $`2^k`$ bound on $`B(n)`$.

No uniform description length of this example is claimed. The partition is nonexplicit. Even a large lower bound on the *cost of repairing this particular dictionary under restricted additions* does not raise the unrestricted floor. The proof below also gives an obligation for **arbitrary** final dictionaries on the same body.

## Two cubes in one band

Use the [local coordinates and old block](tie.md#one-region-with-a-cheap-residual) at `8fbb856bcd4eb2ca8f838a09d0065bd66b3b9340`. In detail, $y$ lists pair inclusion probabilities. These have affine dimension $h$ by the exchange argument there. The last coordinate is determined by the others. Each affine reading is available using the constant and pair slots of the supplied direct mask prices. Project to readings, keeping a fixed linear section and one original vertex over each image vertex. At a generic full-support center $`y^*`$ translate the old body $`Q_0`$ by its local winning vertex, so its support $`h_0`$ is nonnegative everywhere and zero on a band around the center. The old table stays unchanged. Use centered coordinates

```math
                v_i=(y_i-y_i^*)/\alpha,\qquad 1\le i\le h,
                \qquad L=\|v\|_1,\quad w=\|v\|_\infty.
```

Choose $`\alpha\gt0`$ so $`w\le2`$ lies in the feasible image and in the old band, missing all pure readings. This band may also avoid all the [sparse mask hulls](support.md#both-support-requirements-can-be-tight-at-once). On the new block let $`p(x)=1_{x=x_*}`$ for the constant unit-loss word $`x_*`$ of the tie example. Put $`R_y(x)=G_y(x)-p(x)`$ with $`G_y`$ the true target loss. Thus $R$ is nonnegative everywhere and vanishes identically at the zero word and $`x_*`$. Write $`R_y=R_*+\sum_{i=1}^h(y_i-y_i^*)L_i`$. Set the slopes zero for identically zero words. Every other residual is positive at the center. Shrink $`\alpha`$ so $`R_*\ge2\alpha\sum_i|L_i|`$ on all words. Choose $`K\ge 2+\max_x\sum_i|L_i(x)|`$.

Use two cubes with vertices $`A_s,B_s`$ for each sign vector $s$, with respective readings

```math
                  s\cdot v,\qquad 2s\cdot v-h.
```

Take the convex hull of these cubes and $`Q_0+W`$, where $W$ is the hull of $`2h`$ points of readings $`h-1+M(\pm v_i-1)`$ with $`M\ge K+8h+1`$. Its overall support is

```math
          H=\max\{h_0+h-1+M(w-1),\ L,\ 2L-h\}.                        \qquad (1)
```

At $`v=s`$ exactly the two vertices $`A_s,B_s`$ maximize, with common reading $h$, while the old branch has value $`h-1`$. They are distinct since their affine readings differ. Thus both are actual vertices, exposing the segment between them. Every new vertex occurs this way. When $`w\gt2`$ every new vertex loses by at least $K$ since $`h-1+M(w-1)-2hw\ge K`$. As in [the earlier hull proof](tie.md#the-whole-negative-body), use the sum lift for the old branch and homogenize the three branches with nonnegative weights adding to one. Recession directions at weight zero have zero image by boundedness of each branch. Equations are free and arbitrary old fibers are allowed. The lift adds $`O(h)`$ inequalities.

The two types of translation losses, for sign label $t$, are

```math
 T_A(t)=H-L+\sum_i(|v_i|-t_i v_i),\qquad
 T_B(t)=H-2L+h+2\sum_i(|v_i|-t_i v_i).
```

These use $`O(h)`$ separate constant and bit-indicator factors on the blocks. Call $`H-2L+h`$ the outer gap. If the outer gap is less than $c$, then **every** $`|v_i|\gt1/2`$. Indeed $`L\gt h-c`$, and when $`w\ge1`$ the guard gives $`(M-2h)(w-1)\lt1+c`$. Thus $`w\lt1+1/(4h)`$, which holds also for $`w\lt1`$. Subtract $`(h-1)w`$ from the lower bound on $L$. Consequently every mismatch from $`s=\mathrm{sign}(v)`$ costs at least one in either block in this region.

## The two competing factors

On the old block pay the true rows as before. Choose a fixed old decomposition $`q=q_0+w_0`$ for every retained old vertex. Use the old solution, the indicators of guard points for $`h_W-u_y(w_0)`$, and a constant on this block for $`H-h_0-h_W`$. No factor from this block is active on a new column.

On the new block include the translation factors just given and the following word functions, always extended by zero on old vertices. Use the local and external residual payments of the tie example with these base functions and the common positive and negative parts of the slopes,

```math
 \begin{aligned}
       &R_*-2\alpha\sum_i |L_i|,\\[0pt]
       &R_*+K-c\,1_{\{q\in A_Y\}}-\sum_i |L_i|,\qquad
          A_Y=\{A_t:t\in Y\}.
 \end{aligned}                                                       \qquad (2)
```

With a base of coefficient one and slope coefficients $`2\alpha\pm(y_i-y_i^*)`$ in the band, the first pays $`R_y`$. The second with coefficients $`1\pm(y_i-y_i^*)`$ pays $`R_y+K-c\,1_{\{q\in A_Y\}}`$ everywhere. Both bases are nonnegative. Finally include, with $`B_X=\{B_s:s\in X\}`$,

```math
            f=p+c\,1_{\{q\in A_Y\}},\qquad
            g=p+c\,1_{\{q\in B_X\}} .                               \qquad (3)
```

Outside the band use the external payment, $f$ and the translation payments with $K$ subtracted from each block constant. The constants remain nonnegative by (1), giving exact payment. Inside the band pay the local residual and all translation losses. Select one factor from (3) with coefficient one.

* If the outer gap is at least $`1/8`$, use $g$.
* Otherwise take $`s=\mathrm{sign}(v)`$, using the gap calculation with $`1/8`$ in place of $c$. For $`s\in X`$ use $f$ and for $`s\in Y`$ use $g$.

Every charged vertex has translation loss at least $`1/8`$, including all boundary cases. This proves the relative and winner guarantees. Adding $p$ alone gives exactness. Alternatively in the band replace the new translation payment by its true loss minus the chosen extra charge, using one indicator for each new vertex. These coefficients are nonnegative and depend on the mixture only. This proves the translation-only upper bound.

## A partition that works against every final dictionary

Use $`N=2^h`$, $`l=\lfloor2^{h/4}\rfloor`$ and $`m=2^{4h/5}`$. We can choose a single partition such that for every polyhedron $`P\subseteq\mathbb R^h`$ with a lift of cost at most $l$, its set $C$ of **excluded** sign vectors satisfies

```math
                    |C|\ge m\quad\Longrightarrow\quad
                    |Y\cap C|\ge |C|/4.                              \qquad (4)
```

The proof uses the [common-rows counting argument](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-common-rows.md) at `56e01f2d479891f298d765e8bae5ebde564714af`. Here are the details of the needed specialization. Take the joint affine image of all lift variables satisfying the equations, retaining outputs and the $l$ inequality slacks, padding if needed. Except for the empty case, describe the image by at most $`l+h`$ affine equations. At a sign point $t$, membership is feasibility of $`E z=b+Ut,\ z\ge0`$. A feasible combination with smallest support uses independent columns by subtracting a dependence until some coefficient vanishes. Hence the signs of the square minors of $`[E\mid b+Ut]`$ decide membership. They test independence, consistency and the signs of the coefficients on any independent sublist by replacement minors. The last column alone tests empty support.

There are $`O((h+l)^2)`$ real parameters and at most $`N2^{2l+h+1}`$ polynomials of degree at most $`l+1`$ across all sign points. By [Alon and Scheinerman, Theorem 2](https://www.tau.ac.il/~nogaa/PDFS/warren4.pdf#page=3), allowing zeros and padding with constant polynomials, the logarithm of the number of distinct traces is $`O((h+l)^3)=o(m)`$. Color corners independently with equal probabilities. For each fixed $C$ the probability of fewer than $`|C|/4`$ points colored $Y$ is at most $`\exp(-|C|/8)`$ by the binary tail bound. Union over all traces. Both parts also have size at least $`N/3`$ with probability tending to one. Fix one such partition **before** seeing the dictionary.

## The centered signed attack

Now take **any** final nonnegative dictionary $`F'`$ on these physical columns. It need not use (2) or (3). Assume at most $l$ rows are nonzero on the columns $`(0,A_t)`$ for $`t\in Y`$. Allow any finite number of further rows zero there. For every such factor index $i$ write

```math
                  Z_i=\{t\in Y:F'_i(0,A_t)=0\}.
```

From $Y$ remove the union of all $`Z_i`$ of size at most $`2^{h/2}`$, leaving $`Y'`$. At most $`l2^{h/2}\le 2^{3h/4}`$ points were removed since rows vanishing on all of $Y$ cannot participate. Put $`a_i=\min_{t\in Y'}F'_i(0,A_t)`$ and consider the polyhedron

```math
 \begin{aligned}
 P=\Big\{\sum_{t\in Y'}v_t t:\quad
       &\sum_{t\in Y'}v_t=1,\qquad v_t\in\mathbb R,\\[0pt]
       &\sum_{t\in Y'}v_t F'_i(0,A_t)\ge a_i\quad\text{for all }i\Big\}.
 \end{aligned}
```

Crucially $`v_t`$ are **signed**. This lift costs at most $l$ inequalities and contains $`Y'`$. Its excluded set meets $Y$ in at most $`2^{3h/4}\lt m/4`$ points for sufficiently large $h$. By (4) it misses fewer than $m$ points of $X$.

For each $`s\in X\cap P`$ the following alternative holds. Either some factor satisfies

```math
  F'_i(x_*,A_s)\gt0,\qquad F'_i(0,A_s)=F'_i(0,B_s)=0,\qquad
                      |Z_i|\gt 2^{h/2},                              \qquad (5)
```

or there is a simultaneous signed failure at $`v=s`$ in the price coordinates of (1). To see this choose any signed representation of $s$ in $P$ and let $`\nu`$ be the corresponding masses on $`(0,A_t)`$. The vertex readings were realized in a fixed linear section, so the affine combination of these translations is **exactly** $`A_s`$ in ambient coordinates. All factors see nonnegative values on $`\nu`$. If (5) fails, every factor positive at $`(x_*,A_s)`$ sees a strictly positive value on at least one of $`\nu`$, $`(0,A_s)`$ and $`(0,B_s)`$. Indeed any such factor vanishing on both tight zeros has $`|Z_i|\le2^{h/2}`$ and therefore $`a_i\gt0`$.

Choose a common small $`e\gt0`$ by taking the minimum of one and, for each positive trigger entry, the ratio of the sum of these three nonnegative values to that entry. Now take

```math
 z=\tfrac14\left(\nu-e\,\delta_{(x_*,A_s)}
        +(1+e)\delta_{(0,A_s)}+2\delta_{(0,B_s)}\right).              \qquad (6)
```

Then $`F'z\ge0`$ simultaneously. Total mass is one and the translation average is $`(A_s+B_s)/2`$. Translation pairing vanishes. The target pairing, hence the full pairing, is $`-e/4`$. This is the [centered obstruction](center.md) at `334738212db92fc2dd9fa12fa0e2bcb40c974202`, with no sign constraints on possible kernel corrections. The same vector survives every positive dilation of the body with the factors kept at corresponding columns.

**Application to the exhibited dictionary.** No original factor satisfies (5). At $`(x_*,A_s)`$ the local residual factors vanish. The external reserve is positive also at $`(0,A_s)`$. Translation factors cannot distinguish these two words. The factor $g$ is positive at $`(0,B_s)`$, while $f$ is positive on all the zero-word columns over $Y$. No translation-only addition satisfies (5). The restricted count is at most $`O(h)`$ plus the number added, independently of the old input. In fact one can take $`e=c`$. The signed mass $`\nu`$ sees precisely $c$ on $f$ and zero on $g$, while the tight zero at $`B_s`$ pays $`2c`$ to $g$ inside the parentheses in (6). The external reserve has equal values at the trigger and the tight zero at $`A_s`$. The same equality holds for every translation-only row. This proves claim 2, hence the exponential cost. Even arbitrary new rows that each leave at most $`2^{h/2}`$ zeros on the losing list cannot remove these failures within the same restricted count.

## Exact comparison with strict Hamming rank

There is also a quantitative description for **any** partition into two nonempty sets. Let $`D_{XY}`$ have entries equal to Hamming distance from $`s\in X`$ to $`t\in Y`$, $J$ be all ones and

```math
 R(\epsilon)=\mathrm{rank}_+(D_{XY}-\epsilon J),\qquad
 R_{\min}=\min_{0\lt\epsilon\le1} R(\epsilon).
```

Let $`A(c)`$ be the least number of translation-only rows to add to the displayed dictionary for exactness. Then

```math
 R(c/2)-O(h)\le A(c)\le 2R(c)+O(h),\qquad
             R_{\min}-O(h)\le \min_c A(c)\le 2R_{\min}+O(h).                   \qquad (7)
```

For the lower bound evaluate at $`v=s\in X`$. Every row except $f$ that is positive on $`(x_*,A_s)`$ is also positive at one of the two tight zeros, so its coefficient must vanish. Thus $f$ has coefficient exactly one. On $`(0,A_t)`$ for $`t\in Y`$ the true row is $`2D_{XY}(s,t)`$. The remaining factors must pay $`2D_{XY}-cJ`$ on that rectangle. Only $`O(h)`$ original restrictions are nonzero there.

For the upper bound keep the external payment and the local residual as above. Within the band use the same choice of $f$ or $g$. Pay translation losses with the charge subtracted on the marked vertices. Use separate constant and coordinate indicators on the four blocks $`A_X,A_Y,B_X,B_Y`$, costing $`O(h)`$ rows. When the outer gap is at least $`1/8`$, simply reduce the constant on $`B_X`$ by $c$. Otherwise every mismatch costs more than one. The marked block has the opposite sign class from $`s=\mathrm{sign}(v)`$. On it subtract one from each mismatch coefficient and supply the Hamming distance minus $c$ from one of two fixed width-$`R(c)`$ factorizations, for the rectangle and its transpose. The other blocks need no changes. These additions depend only on the translation. They are valid across every mixture. Finally when $`0\lt c\le\epsilon`$ we have $`R(c)\le R(\epsilon)+1`$ by adding a nonnegative constant, proving the last bound. This comparison prices the repairs while allowing the original coefficients to be chosen again.

## Sources and checks

The matrix obstruction is established background. [Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) relates the minimum shifted rank to separation of Boolean subsets up to an additive $`2h+1`$. [Lemma 3.12 and Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) treat an everywhere positive summand and strict rank. The [earlier local comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior/comparison.md#one-required-rectangle-versus-all-signed-slots) at `fb49aba9fee50b82df8d2279cea5fccca5e54110` already singles out a prescribed positive rectangle. [Hrubeš and Talebanfard, Theorem 1](https://arxiv.org/pdf/2105.11996#page=3) give an exponential worst-case separation lower bound and a general upper bound. The new steps here are forcing the rectangle by actual **winning word payments**, paying the rest of the continuum at the stated cost, and obtaining signed vectors against the final dictionary at many tied edges by (4)–(6). The [guarded completion argument](../../reports/2027-01-01-completion.md) at `32b999167d52346b7a447e7ddc1fa3ed65c632b4` instead fixes functions of the mixtures and charges alternative physical completions.

Local semantic and text comparisons used Hamming distance, strict rank, separation and support restrictions. The local semantic index indicated staleness. Under both identifiers for [the cube separation paper](https://doi.org/10.1007/s00454-022-00419-3) the offline index gave four S2AG citations and 19 references, and one Crossref match in each direction. For [the strict rank paper](https://doi.org/10.1007/s00037-020-00196-6) it gave two S2AG citations and 26 references and two Crossref references. The [sign bound](https://doi.org/10.1007/BF00143892) had no local identifier match. Sources were S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv 316 with metadata through 2026-12-29, and Crossref to arXiv 2026-07. Public title searches and the linked primary statements supplement these incomplete results. The preprint and journal versions were not compared line by line. No priority or independent verdict.

[Corners.lean](Corners.lean) checks seven local claims including the outer gap implication, mismatch deductions, compulsory coefficient, simultaneous step, midpoint and carrier pairings. Lean 4.19.0 with zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. [corners.py](corners.py) checks 1,331 exact points in a three-coordinate slice, 2,560 residual rows and four signed witnesses, including $`c=10^{-6}`$. Its small partition illustrates the geometry and does not test the asymptotic trace count. The trace argument, choice of partition, full lift and rank comparisons remain hand proofs.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/corners.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Corners.lean")
node graph/github_math.cjs "$t/corners.md"
```
