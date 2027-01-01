# Linearly many prices can suffice while exponentially many sequences are necessary

**Supervisor candidate for [faces](../../../../../OBLIGATIONS.md).** For every full exact cover there is a list of at most $2k$ prices whose iterated exposures give one convex support with zero marked loss for **all** balanced words. The expression can be very long. For some full exact covers, serving even a constant fraction requires $`k-o(k)`$ distinct prices and $`2^{k-o(k)}`$ different sequences of exposures after expanding linear combinations. This holds even with arbitrary signed coefficients, unlimited readouts and free lifts.

This resolves the worst-case **number of distinct prices** up to a constant factor in [SUBTRACT's model](../tickets/ac-subtract-span/prices.md). It also shows why counting only those prices cannot pay for the lift. The example is large. The target size $L(k)$ remains open.

## Cost model and result

Use [the brief](../../../SPRINT.md), with inputs zero and real prices $`w=(a,y)`$, one physical cost per binary addition or maximum, arbitrary sharing, repetitions, depth and discarded wires, no designated output. Write $`H_X=(1,-p(X))`$ for the height and negative singleton and pair indicators of a word. At a tie $`H_X w=0`$ with all other gaps positive, remove just the nonparallel within-wire ties. Some maximum must expose a nonpoint face there. There is no lower bound on margins.

Use $`n=4\lfloor k/4\rfloor=4r`$, $`r\ge2`$ and $`\mathcal B`$ the balanced $2r$-subsets of the first $n$ positions. A word in this family has spare bits zero. Put $`N=|\mathcal B|`$. The price $`w_B`$ has height $`r^2`$, singles $2r-1$ on $B$, pairs $-2$ within $B$, spare singles $-1$, other entries zero. Thus

```math
 H_Z w_B=(|Z\cap B|-r)^2+|Z\setminus[n]|.
```

For $`X\in\mathcal B`$ take uniform marks $`B\in\mathcal B`$ with $`|B\cap X|=r`$, and write $z_X$ for their mean price. Exactly $X$ and $`\bar X=[n]\setminus X`$ have zero gap at $z_X$. Indeed, each half contributes an independent uniform $r$-subset. Constancy of the intersection forces membership constant on each half by exchanging two positions. The two complementary words have the same marks and mean.

Start with the actual support functions of every wire. Allow arbitrary finite real linear combinations and arbitrary sequences of exposures
$`D_u f(v)=\lim_{\epsilon\downarrow0}(f(u+\epsilon v)-f(u))/\epsilon`$.
The operation is linear in $f$ and sends a polytope support to the support of its exposed face. Thus each expression expands into signed terms, each a wire with an ordered sequence of prices applied to it. Count $q$ distinct prices in total and $F$ distinct sequences in the expansion over all readouts, allowing the empty sequence. A shared sequence used at many wires counts once. There is no requirement that intermediate combinations be convex.

An output of this test is a globally convex support $h_M$. It serves $X$ when the maximizing face $`M^{z_X}`$ contains a segment of difference $`\lambda H_X`$ for positive $`\lambda`$, and

```math
 J_X(M)=\mathbb E_{B\mid X} h_M(w_B)-h_M(z_X)\le n^2\lambda .
```

These supports are auxiliary geometric objects. No new maximum may be inserted in forming them. In particular this is a question about the closure of a **given** graph.

* **Every** full cover permits $`q\le2k`$, $`F\le N`$, one support serving all $N$ words with zero loss and a real lift of at most $2N$ inequalities.
* For all sufficiently large $k$ **one** full cover satisfies the following bound on the number $s_0$ of words served by any family of such expressions. Put $`h=\lceil 3\sqrt n\rceil`$, $`b_n=\sum_{i=0}^{h-1}\binom ni=2^{O(\sqrt n\log n)}`$. Then

```math
                       s_0\le 2 b_n \min(F,2^q).                       \qquad (1)
```

The second result is simultaneous over every choice of real prices. The factor two allows credit via the complementary word. Since $`N\ge2^n/(n+1)`$, (1) implies the stated orders. For $F$ the same bound works with the number of distinct **sets of prices** underlying the sequences. If every sequence has length at most $l$, replace $2^q$ by $`\sum_{i=0}^{\min(l,q)}\binom qi`$.

## Two prices per position suffice

For position $i$ and bit $b$ take a price whose gap on $Z$ is

```math
       \mathbf1_{\{Z_i\ne b\}}
        \left(1+\sum_{j\ne i} R^j Z_j\right),\qquad R=2^{s+4},
```

where $s$ is the total size of the supplied cover and indices start at one. This is a quadratic polynomial on bits and so is a price. For a given word $X$ use the $k$ prices with $b=X_i$, in position order. Their successive exposures equal exposure at a sum with sufficiently rapidly decreasing positive weights, simultaneously on every wire by finiteness. This is a simple wall price for $X$.

It is generic as well. A within-wire vertex difference killed by all $k$ prices must annihilate each coefficient of every displayed polynomial in $R$. Indeed each vertex has nonnegative integer entries of sum at most $2^s$ by gate induction. Each integer coefficient after pairing is bounded in absolute value by $`2^{s+2}`$. Reduction modulo $R$ and division, successively, force all coefficients zero. The forms on words given by the individual mismatches and their products with $Z_j$ span all multilinear quadratics of degree at most two vanishing at $X$. They span the centered singles and, after taking out linear terms, one form for each distinct pair. Hence the difference is parallel to $H_X$. Differences not killed by every price stay nonzero under sufficiently small successive weights.

Use the sum of all physical maximum polytopes once. Its iterated face is thus a nondegenerate segment parallel to $H_X$, by coverage. Sum those segments over the balanced words. The higher endpoint in every summand attains at every row, since all gaps are nonnegative. This gives zero loss. At $z_X$ the corresponding segment is exposed and can be translated by attaining points of the others. A product of $N$ intervals followed by addition gives the stated lift. This charges a separate interval for each word.

## A transverse test for every large set of simultaneous ties

Work in the $`d=n(n+1)/2`$ free horizontal coordinates. For a fixed balanced $X$ let $W$ be the direction space of the affine hull of the horizontal parts of its marks. Then

```math
                           \dim W=d-2n-1 .                             \qquad (2)
```

To see this put $m=2r$. On the uniform $r$-slice of one half the pair monomials are independent. If their weighted sum vanishes, swapping $i$ for $j$ makes every sum over $r-1$ of the remaining $m-2$ coefficient differences zero. Exchanging elements in these sums makes the differences equal, hence zero since $`1\le r-1\lt m-2`$. All original pair coefficients are then equal and vanish. The pair span includes the singles and constants by the fixed weight. The centered singles span $m-1$ dimensions. On the product of the halves, the two pair spans overlap only in constants. The products of centered singles between halves add $`(m-1)^2`$ independent dimensions, orthogonal to the separate spans by independence and centering. This also spans all cross products after adjoining the separate spans. Removing the constant gives $`2\binom m2-2+(m-1)^2`$ as claimed. The nonzero coordinate scales in $w_B$ do not affect this count.

Choose a rational space $U_X$ of horizontal linear forms, all vanishing at $z_X$, restricting bijectively to Choose a rational space $U_X$ of horizontal linear forms, all vanishing at $z_X$, restricting bijectively to W^*`$. This is possible since the horizontal mean is outside $W$ by the sum of its singles. Extend a basis of $W$ by that mean and then coordinate vectors, and use the dual forms for the first part. All forms ignore spare coordinates and height.

If $`S\subseteq\mathcal B`$ has more than $b_n$ elements, the span of $`H_Y-H_Z`$ for $`Y,Z\in S`$ has dimension greater than $2n+1$. Indeed $S$ realizes every pattern on some $h$ positions by the shattering bound. To recall the count, split on the last position and take the union and intersection of the two traces. Their sizes add to the original size. If the original shatters no $h$ positions, the union shatters no $h$ and the intersection no $h-1$. Induction by Pascal's identity, with the empty family and zero positions as base cases, gives the bound. The projected differences now span $`h(h+1)/2`$ dimensions by evaluating at the empty pattern, singles and pairs.

Consequently for each $X$ there is a finite list of nonzero integral forms $T$ in $U_X$ with this property.

> Whenever more than $b_n$ balanced words tie the apex at every price in a sequence, at least one listed $T$ vanishes on the entire sequence.

For each independent collection of $2n+2$ balanced differences include one nonzero member of the intersection of their span with $U_X$. The dimension inequality guarantees one, and rational coefficients can be cleared. A large set of simultaneous ties supplies such a collection. This works also for the empty sequence.

## The graph

For every realizable strict sign pattern of this list include a separate terminal for $X$. Orient all forms in that terminal so that they are **negative** on the corresponding open region. With index $j$ ranging over all these terminals for all balanced words, write $X_j$ for its label, $`\mathcal T_j`$ for its oriented list and $A_j$ for a positive integer scale. Its support, up to translation, is

```math
       \max\left(\max\big(0,\ \{ A_jT(w):T\in\mathcal T_j\}\big),\space
                       -H_{X_j}w\right).                             \qquad (3)
```

Build the inner maximum first. All its prefixes have purely horizontal differences. Use a single common integral translation of the arms in each terminal to make their coefficients nonnegative, paid by additions and doublings. No two terminals need share a gate. Give each remaining word its own comparison between zero and its negative gap, with the same translation convention. Thus all intermediate wires are either linear, have only horizontal differences or are the stated final comparisons. The graph is finite and contains no output requirement.

At every price a region of weakly nonpositive oriented forms exists for each label, by taking the closure of a strict region. At a true wall the corresponding terminal exposes both zero and the negative gap up to translation. This is full coverage including ties between auxiliary forms. The graph works exactly at arbitrarily small margins.

**Probes.** For each $j$ choose a rational convex combination $v_j$ of the marked prices for $X_j$ at which **all** forms of $`\mathcal T_j`$ are strictly positive. Reverse any realizing direction. Its evaluations on $U_{X_j}$ can be matched by a direction of $W$ by the dual isomorphism. The mean is in the relative interior of the convex hull of the marks, so a small step from the mean in that direction works. All conditions admit rational choices. In particular both complementary gaps vanish at $v_j$.

**Scales.** Over every listed form and every probe or mean, bound nonzero absolute evaluations between $`\eta\gt0`$ and $`R_0\ge\eta`$. Let $K_0$ count all balanced terminals and let $P_0$ count marks of a single word. Choose integer scales in order with

```math
 D_j=A_j\eta,\qquad B_j=A_jR_0,\qquad
 D_1\gt 2P_0 K_0 n^2,\qquad D_{j+1}\gt 2B_j .
```

At a mean $z_X$, a terminal for any label other than $X,\bar X$ has a negative-gap value strictly negative, of magnitude at most $n^2$. It cannot tie a horizontal arm, even in a subset of the arms. This is why the proof covers arbitrary prior exposures, including ones dropping the zero arm.

The size of this example matters. It uses at least one terminal per label. For an upper estimate there are $`2^{O(n^2)}`$ listed forms per label and $`2^{O(n^4)}`$ regions. The latter follows by adding one hyperplane at a time, with the new regions bounded by the regions on that hyperplane, hence at most the sum of binomial coefficients through dimension $d$. Integral forms need only polynomial bit size by minors of the rational systems above. For the probes one may use at most $d+1$ marks in a convex combination by affine dependence. In that simplex take a vertex maximizing the common lower bound on the oriented forms. Its positive value and the weights have polynomial bit size by the same determinant bound. Thus the finite scales can have bit length $`2^{O(n^4)}`$ by using a fixed integral growth factor larger than $`2R_0/\eta`$. Including all additions, a size $`2^{O(k^4)}`$ suffices. The argument makes no assertion on cheap presentations.

## Why signed cancellation cannot avoid the price count

For each sequence $I$ used in an expansion put

```math
           S_I=\{Y\in\mathcal B:H_Yu=0\text{ for every price }u\in I\}.
```

Set aside all words belonging to some $S_I$ of size at most $b_n$, and their complements. At most $`2 b_n\min(F,2^q)`$ words are set aside, since only the subset of prices matters. Fix any remaining $X$ and a convex readout $h_M$. Take its exposed support at $z_X$, denoting the face by $P$. This adds a single directional derivative **after** the expansions, and distributes over all signed terms. Each term retains a subset of its original arms.

Only occurrences of terminals for $X$ or $`\bar X`$ can contribute vertical width. In such an occurrence with width, the negative-gap arm and at least one horizontal arm remain. There is always a **nonzero** horizontal form remaining before translation. Indeed if zero is absent this is automatic. If both zero and the negative gap survive, the label belongs to $S_I$, which must have more than $b_n$ elements. A listed form vanishes throughout $I$, so it survives alongside zero. Every listed form ties at $z_X$ for its own word and its complement.

Group the occurrences with width by their original physical terminal. Write $a_j$ for the sum of their signed coefficients, zero for empty groups. Evaluation at both height directions gives

```math
                  W=h_P(e)+h_P(-e)=\sum_j a_j,                       \qquad (4)
```

because each such occurrence has vertical width one. Negative coefficients are allowed. Write $l$ for the least height in $P$ and fix a point $p$ of that height. For a terminal $j$ of $X$ or $`\bar X`$, put $`f(t)=h_P(v_j+t e)`$. Up to an affine function this is a signed sum of hinges $`\max(-t,C)`$. Each occurrence with width in group $j$ has $`D_j\le C\le B_j`$ by the positive probe, even if different subsets of forms survived. For every other group, $`C\le D_j/2`$ or $`C\ge2B_j`$ by the scale separation, allowing negative or zero values as well. Thus

```math
 a_j=\frac{2(f(-D_j/2)-f(-D_j))}{D_j}
         -\frac{f(-B_j)-f(-2B_j)}{B_j}.                               \qquad (5)
```

Indeed the two secants agree on affine terms and on every hinge outside the indicated band. On the selected hinges the first slope is zero and the second is $-1$. The latter secant of $f$ has slope at least $l$ since all slopes come from $P$. Convexity and the fixed point give

```math
 f(0)\ge 2f(-D_j/2)-f(-D_j)
       \ge f(-D_j)+D_j(l+a_j)
       \ge p\cdot v_j+D_j a_j .
```

The function $`h_M-p`$ in the sense of subtracting the linear form of $p$ is nonnegative and convex. Its mean on the marks is $J_X(M)$ since $p$ attains at $z_X$. Its value at any convex combination of marks is at most $`P_0 J_X(M)`$. As $`h_M\ge h_P`$, this bounds $`D_j a_j`$ from above. It also bounds $`D_1 a_j`$ even if $a_j$ is negative. Summing (4) now gives

```math
                    D_1 W\le K_0P_0 J_X(M).
```

A qualifying segment would have $`0\lt\lambda\le W`$, impossible at $`J_X(M)\le n^2\lambda`$. The argument applies to each readout separately, proving (1).

## Boundaries, attribution and checks

The construction uses only exact supporting faces. Unrelated comparisons can be retained before applying the universal upper argument. In the lower example extra horizontal comparisons and linear offsets leave the vertical test unchanged. Arbitrary additional maxima can supply new terms and are outside that example. Neither the exact aggregate identity nor small uniform approximation supplies a cheap lift of the sum of all the exposed segments. In particular (1) does not price arbitrary changes to the graph, real lifts alone, or the minimum number of physical gates. The point is the difference between a short list of directions and the number of different faces it can generate.

The model and signed secant idea come from [SUBTRACT's shifted copies](../tickets/ac-subtract-span/shear.md) and [distinct-price question](../tickets/ac-subtract-span/prices.md) at `50207ec33d7f1015c62f41d66a3e49f50a8920dd`. The latter gives a sharp square-root budget for a different, smaller family with an external sensitivity input. Here we use the dimension of the mark slice and different scales for different terminal comparisons. Compare the small-span shattering argument in [CHARGE's direct pullbacks](../tickets/ac-charge-rank/survival.md) at `6d3ad9ad8e4a52404126e8a966032c27cd160250`. The count used here is proved above. Neither the sensitivity theorem nor the external rectangle bounds enter (1). The separate [layer estimate](../tickets/ac-subtract/layers.md) explains why a polynomial list of cheap lifts at much smaller loss would matter for the unrestricted question.

[Lean](ExposureBands.lean) checks isolation by the two secants for arbitrary finite signed combinations of hinges, the support slack inequality, summation and count arithmetic. The eight local reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](exposure_bands.py) cover 124 flag spans, 5,456 tightness tests, the mark dimensions 19 and 53 at eight and twelve positions, and 96 isolations with every nonempty sublist of two horizontal forms and optional zero. These fixtures omit the asymptotic list construction. The geometric and size proofs, including realization of probes, are written arguments. No independent review or priority finding.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/exposure_bands.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/ExposureBands.lean")
node graph/github_math.cjs "$D/exposure-bands.md"
```
