# One joint scalar on supplied matching witnesses

WILD · [Dimension argument](span.md) · [Exact checks](test_joint.py)

Fix $L$ simultaneous vector rules. Each gets arbitrary separate real features of $x$ and $y$ with no dimension or computational limits, then $g$ joint scalar values and a fixed affine output. Thus rule $c$ has form

```math
A_c(x)+B_c(y)+D_c f_c(x,y),\qquad \mathop{\mathrm{rank}}\nolimits D_c\le g .
```

All maps precede the input. Selection of a successful rule may look at both arguments for free. Different coordinates cannot select different rules. Even the joint values can be arbitrary functions unless their calculation is specifically charged. The model includes one binary maximum with separate preprocessing when $g=1$. A separate output map for each vertex, or additional nonlinear decoding of a joint real, changes the model.

## First test on the earlier matching graph

Use [the separate-feature test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/separate.md) and [its flow definitions](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/squares.md) at `4b03cbad0e58b86450806d6dfc3b340f7ff41a1e`. In either transfer direction, with $n$ groups of four layers, a successful rule must produce the signs $`(-1)^{x_i+y_i}`$ simultaneously by affine readings if the total absolute projected error is below $1/2$.

To recall the reduction, let $d=0$ for $U$ to $V$ and $d=1$ in reverse. In each group take the letters $o,j,j,o$ with

```math
o=(1,0,0,0,y_i,d y_i),\qquad j=(x_i,0,d,0,1-d,0).
```

A letter $(b,u,v,w,s,t)$ reports $(b,u,v,w,bu+s,bv,bw+t)$. The source switches vanish and destination switches are $`y_i,x_i,x_i,y_i`$. The source arc indicators therefore split by side. For each designated letter the unit-box price $(2b-1,-1,2v-1,-1,2s-1,0,2t-1)$ loses at least one for any change to $b,v,s,t$, since the remaining terms $-u'+(2s-1)b'u'-w'+(2t-1)b'w'$ are nonpositive. Path decomposition of a feasible output leaves strictly more than half the mass correct in all these bits. State-zero minus state-one mass at each midpoint gives the signs. This uses the earlier path realization as a premise for its interpretation on the original matching graph.

**Branching baseline.** One physical binary maximum per rule gives at most $2L$ separately additive formulas. Either branch suffices at equality. The earlier collision count immediately gives $`(2L)^2 3^n\ge4^n`$. This deduction alone gives no new gate lower bound.

**An arbitrary joint scalar.** Even with no branch or regularity restriction, $`L^2(1+n/3)3^n\ge4^n`$ for $g=1$. Choose one successful color per cell. For fixed rows $x,x'$ at Hamming distance $d$ and a common color in column $y$, subtract their sign readings at the $d$ changed positions. The result lies on a fixed affine line or point because the column term cancels. Its strict signs determine the $d$ corresponding bits of $y$. At most $d+1$ strict orthants meet the line, since each nonconstant coordinate has at most one zero, and an identically zero coordinate gives no successful strict signs. So there are at most $`(d+1)2^{n-d}`$ such columns. For $`N=2^n`$, Cauchy applied to the $NL$ counts of rows per column and color gives

```math
\frac{N^4}{NL}\le LN\sum_{d=0}^n\binom nd(d+1)2^{n-d}
=LN(1+n/3)3^n .
```

For **one** rule, $g\ge n$ even with arbitrary joint values. Take alternating sums at the four corners $x,\bar x$ and $y,\bar y$, where the bars complement all bits. Every term reinforces the desired strict sign in every position. As $y$ varies these mixed differences meet every open orthant. A proper linear subspace misses at least one, by choosing the signs of a nonzero annihilating functional. This argument applies to the linear image of $`D_1`$ under the simultaneous readings. The earlier linear-size circuit on the full flows thus has the right order even with free separate features.

## A sharp control using independent matching components

Use $k\ge1$ row bits and $\ell\ge1$ payload bits per row bit. In coordinates $(x,y)$ take $`C=[0,1]^k\times\{0\}`$ and $`Q=\{0\}\times[0,1]^{k\ell}`$. Each bit is a perfect matching of a disjoint $`K_{2,2}`$ in its one-coordinate affine chart, read by a fixed edge. Unused components may be fixed to their zero matching. The error is measured in these chart coordinates.

For $R=C+Q$ use the supplied lift $(a,b,z)$, projecting to $(a,b)$. At each incidence $(i,j)$ require

```math
0\le z_{ij},\qquad a_i+b_{ij}-1\le z_{ij},\qquad
z_{ij}\le a_i,\qquad z_{ij}\le b_{ij}.
```

These are the standard [McCormick inequalities, equation (2)](https://arxiv.org/pdf/1702.04813v3#page=2). They imply the unit bounds and realize the whole product by $`z_{ij}=\min(a_i,b_{ij})`$. They force $`z_{ij}=x_i y_{ij}`$ on endpoints. There are $4k\ell$ inequalities, $k+2k\ell$ variables and $O(k\ell)$ nonzeros. One layer of $k\ell$ negated binary maxima with linear wiring computes the displayed section even on fractional inputs.

On the price $(0,2y-1)$ the negative optimizer is uniquely $y$ and **every** $x$ ties. Retaining all these choices already tests the entire endpoint grid. Let the projected error be at most $\epsilon\lt1/2$ in total one-norm. Then the readings

```math
1-2a_i-2b_{ij}+4z_{ij}
```

have strict signs $`(-1)^{x_i+y_{ij}}`$. Indeed $z,a-z,b-z,1-a-b+z$ are probabilities of $11,10,01,00$ with the indicated marginals. The probability of any error on that pair is at most $\epsilon$. The reading is expected signed agreement.

* With one rule the complementary four-corner argument now forces $g\ge k\ell$. The min section attains it. For $k=1$ the threshold is sharp. At error $1/2$ set $a=1/2$, $b=y$, $z=y/2$ using no joint feature.
* With one arbitrary joint scalar **per rule**, take $\ell=6k+2$. The exact minimum list size on endpoints is $`2^k`$, even at the stated error. If $`L\lt2^k`$, choose a uniform payload. For a pair of distinct rows fix one changed block. By the line argument the probability that one specified rule serves both rows is at most $`(\ell+1)2^{-\ell}`$. Since $`2^k\binom{2^k}{2}(\ell+1)2^{-\ell}\lt1`$, there is a column where no rule can serve any pair. The bound follows. For the upper bound fix one rule per $x$, with $z$ linear in $y$.
* More generally at **zero error**, for $0\le t\le k$, $g=t\ell$ and $\ell\ge k(k+2)$, the minimum is $`2^{k-t}`$. Fix the last $k-t$ bits per rule and use the $t\ell$ minima on the rest. For necessity assume $`L\lt2^{k-t}`$ and $t\lt k$. If a rule serves rows varying in at least $r=t+1$ positions in a column, take a base row and $r$ others witnessing changes at those positions, allowing repetitions. Sum their $z$ differences from the base. For fixed tuple and rule this lies in a translate of a space of dimension at most $g$. Its target on the $r$ blocks equals the corresponding payload multiplied by a nonsingular diagonal matrix. Changes from a fixed binary base in a given position all have the same sign. An affine space of dimension at most $g$ contains at most $`2^g`$ such scaled cube points by projecting injectively onto independent coordinates. Thus the probability for this tuple is at most $`2^{g-r\ell}`$. The union over rules and tuples costs at most $`L 2^{k(r+1)-\ell}\lt1`$. At some column each rule therefore fixes all but at most $t$ row bits, serving at most $`2^t`$ rows. This is insufficient.

## What the scalar graph actually sees

For every signed price $(u,v)$ the scalar difference is $`\sum_i\max(0,u_i)`$, using just $k$ physical maxima, linear wiring and maximum depth one. The separate supports share the payload sum and need $k+k\ell$ maxima together. The product lift with no $z$ uses $2(k+k\ell)$ inequalities and the additive rule $(x,y)$ with $g=0$. It retains every projected maximizing pair at every price. All these graphs and lifts have bounded integer entries and sparse descriptions of $O(k\ell\log(2k\ell))$ bits or less, apart from the explicitly exponential lists. The fixed-lift gap is unbounded even at $k=1$.

Independent choices at ties do not in general subtract to a valid witness. At zero take $(x,y)$ on the positive side and $(0,y')$ on the negative side with $y'\ne y$. Their difference lies outside $C$. For a specified $x$ any given $y'$ is compatible with $(x,y')$. These statements distinguish a full compatible relation, a section through a supplied lift and the scalar value. [Testing arbitrary redesign](prices.md) requires a separate lower bound.
