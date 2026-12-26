# One more residual still requires linearly many rows

**Decision.** Write $t$ for the number of sites, $q$ for the budget of each pointer and $r$ for the decoder's total row budget. With one transcript-selected extra residual at the decoder, every exact graph satisfies

```math
t\le 8q+4r+15 .
```

In particular $`q+r\ge\lceil(t-15)/8\rceil`$. The [previous construction](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets) still works when $`2q+r\ge t`$, by ignoring the optional observation. The lower bound allows any finite number of labels. The upper bound allows an arbitrary table and makes no uniform efficiency claim.

The [previous signed test](../ge-parity-decoding/proof.md) can give nonzero mass to a single label and answer, even on a component whose two endpoints are always correct. We give this example below. The repair accounts for all four tags in the affine span of the three observations on an edge.

## Exact setting

Keep the [parent relation and pointer model](../ge-parity-decoding/proof.md#model) at `4f31bc47216ac094fa61529db4e689c61ef7fbdd`. For $`t\ge1`$ take independent input rows consisting of a two-bit target $`b_i`$ and two-by-three binary blocks $`B_{ij}`$ for $`j\ne i`$. The diagonal blocks are zero. Put $`m=2+6(t-1)`$ and $`N=tm`$. A tag $u$ has three bits per site. Arithmetic inside the residual is binary.

```math
R(u)=b+Bu,\qquad
V_u=[\forall i,\ (u_i\ne0)\Longleftrightarrow(R_i(u)=0)] .
```

The [parity identity](../ge-parity/proof.md) ensures that a valid tag exists. The lower bound below is an integer argument and uses no existence assumption about particular tags.

Give each of $L$ labels an arbitrary fixed observation tag $w$, with repetitions allowed. Each successor and predecessor has its own $`R(w)`$ and at most $q$ adaptive block rows of $B$. One row probe determines the target there as well. Retain exactly the mutually chosen edges. Null pointers are allowed. The distinguished vertex has no predecessor and is a proper source on every input, with its successor charged like the others.

Every other proper source and every proper sink must return a valid tag $d$ on the same input. The decoder sees $`R(w)`$ and makes at most $r$ adaptive block row probes in total. At any point it may choose **one** tag $a$ from its own transcript and obtain $`R(a)`$. Later probes and the answer may depend on this residual. A skipped observation can be padded by repeating $w$. There is no other input-dependent information, including any sign bit or neighbor's transcript. All choices are deterministic, with unrestricted computation. Complete decoder branches never required to be correct by arbitrary behavior within budget.

## Signed grouping survives adaptation

For a nondistinguished vertex $v$ and a possible answer $d$ put

```math
f_{v,d}=[d_v=d]\sum_p(E_{pv}-E_{vp}),
```

where $`d_v`$ is its decoder and $`E_{pv}`$ indicates a retained edge. Every edge cancels globally, and the distinguished vertex contributes $`-1`$. Hence $`\sum_{v\ne *,d} f_{v,d}=1`$ pointwise. Each $`f_{v,d}`$ is supported on $`V_d=1`$. This uses both signs of imbalance and only asserts correctness after subtracting the two incidences.

Fix $v,d$ and write $`f=f_{v,d}`$. Expand $f$ as a sum of signed terms $g$ for individual incidences. Refine by the chosen extra tag $a$ and the union $S$ of all rows queried by the two pointers testing that edge and the decoder at $v$. With $z$ the neighbor's tag, each term depends only on

```math
R(w),\ R(z),\ R(a),\quad (B_i)_{i\in S},
\qquad |S|\le s=2q+r .
```

Indeed, starting on a matching input, fixing these observations fixes both pointer paths and the decoder path up to the extra query, hence the chosen tag. After that query the rest of the path is fixed as well. Starting from either input proves equality even when the indicator of a specified refinement is zero. The observation $w$ is shared by **all** terms of $f$. There is no assumption that $a$ or $z$ is shared.

## What can survive the three observations

The affine span of $`w,z,a`$ in the binary tag space is

```math
C=\{w,z,a,w+z+a\}.
```

It includes $w$ and has size at most four. Every tag in $C$ has its residual determined by the three observed residuals. The following argument also covers repeated observations.

For a tag $`u\notin C`$ there is a binary affine scalar function zero on the observed tags and one on $u$ using at most **three bits** of its argument, hence at most three sites. Pick a bit where $u$ differs from $`w+z+a`$. Either all three observed tags differ from $u$ there or just one does. In the first case that bit alone suffices, complemented if necessary. In the second case choose one bit distinguishing $u$ from each of the other two tags. Projecting to these two bits still separates $u$ from those tags. Up to three distinct binary points are affinely independent, so there is an affine function taking the required values there. Correct its value at the first tag by adding, if needed, the first chosen bit translated to vanish at $u$ and the other two tags.

Let $A$ be any group of at least $`s+4`$ rows. Choose $`i\in A\setminus S`$ outside those three sites. In row $i$ add the scalar affine function times an arbitrary pair of bits to the residual map, changing the corresponding input coefficients and target. This respects the zero diagonal because site $i$ is unused. It preserves all observations of $g$ and changes $`R_i(u)`$ by that arbitrary pair. Translation is a bijection of the full input space.

Use the [centered contrasts](../ge-parity-pointers/proof.md#two-disjoint-groups-of-rows) in order $00,01,10,11$,

```math
h_0=(-3,1,1,1),\qquad h_c=(1,-1,0,0)\ (c\ne0),\qquad
H_A(u)=\prod_{i\in A}h_{u_i}(R_i(u)).
```

Each contrast sums to zero and is one at every permitted value. Consequently $`H_A(u)g`$ has total zero, also after multiplication by any function of $`R(w)`$ and any factors using only rows outside $A$. Sum over the four translations just constructed. Only the factor at row $i$ changes, and its sum is zero.

## A signed test for any number of groups

Take an ordered list $G$ of disjoint nonempty row groups, a finite tag set $U$ and an integer parameter $k$. Suppress the common input. Define

```math
\begin{aligned}
D([],U,k)&=1,\\[0pt]
D(A::G,U,k)&=\sum_{u\in U}H_A(u)D(G,U\setminus\{u\},k)
                         - kD(G,U,k+1).
\end{aligned}
```

In the expansion, assign distinct tags to any subset of the groups. Leaving $j$ groups empty costs the coefficient $`(-1)^j k(k+1)\cdots(k+j-1)`$, with empty product one. In particular $`k=0`$ keeps just the full injections. At $`k=1`$ with two groups this is exactly the parent's test.

Two properties give the transfer.

1. For $n$ groups the mean of $`D(G,U,1)`$ over all inputs is $`(-1)^n n!`$. Every nonempty assignment contains a centered factor independent of the others because the groups are disjoint. Only the all-empty assignment contributes.
2. If $`d\notin U`$ and $`V_d=1`$, then

```math
D(G,U\cup\{d\},k+1)=D(G,U,k).
```

For the second identity use induction on the list, simultaneously for all $U,k$. At the first group $A$ every tag other than $d$ permits removing $d$ by induction in the remaining list. The choice of $d$ contributes $`D(G',U,k+1)`$ for the tail $`G'`$ because $`H_A(d)=1`$. Skipping $A$ contributes $`-(k+1)D(G',U,k+1)`$ by induction. Together they give the required coefficient $`-k`$. The empty list gives one on both sides.

## Four groups suffice

Suppose $`t\ge 4(s+4)`$. Choose four disjoint groups $G$ each of size $`s+4`$. Let $T$ be the set of all tags. On the support of $f$ the second identity with $`k=0`$ gives

```math
D(G,T,1)f=D(G,T\setminus\{d\},0)f .
```

Both sides vanish elsewhere. Thus only full injections of four distinct tags avoiding $d$ remain. Consider any such injection.

* If it avoids $w$ as well, leave it unchanged.
* Otherwise it uses $w$ in exactly one group $A$. Replace that group's tag by $d$ and keep $`H_A(w)`$ as a separate multiplier. This preserves the product times $f$ since $`H_A(d)=1`$ on its support. There are still four distinct tags, now avoiding $w$.

Only now expand $f$ into the terms $g$. The separate multiplier, if present, is a function of the common observation $`R(w)`$. For each term, its set $C$ has at most three tags other than $w$. At least one assigned tag lies outside $C$. The translation in its group gives total zero. This argument can choose a different group for each term.

It follows that $`\sum_x D(G,T,1) f_{v,d}=0`$ for every nondistinguished label and answer. Summing gives $`\sum_x D(G,T,1)=0`$, contradicting the total $`24\cdot 2^N`$. Thus $`t\le4(2q+r+4)-1`$. The same proof may take $s$ to be a bound on the actual union of the three logs.

## Why the two-group calculation fails

Take $`t\ge16`$ and constant words $`w_i=001`$, $`z_i=010`$, $`a_i=100`$ at every site. Add two labels with tags $w,z$ and a possible edge from the first to the second. The first names the second as successor if $`R(w)=0`$. The second names the first as predecessor if $`R(z)=0`$. Leave all other pointers in this component null. The second reports $z$. The first queries $`R(a)`$ and reports $a$ if it vanishes, otherwise $w$. Both endpoints are valid whenever present, and the component uses zero paid rows. It can be appended to a graph with a proper distinguished source. It makes no assertion that the entire graph can be obtained with zero paid rows.

For the first label and answer $a$ the signed function is minus the indicator of $`R(w)=R(z)=R(a)=0`$. This event has probability $`4^{-3t}`$ since the three punctures are distinct in every row. The tag $`w+z+a`$ has word $111$ everywhere and also has zero residual. Thus all four tags in $C$ are valid. On groups of size at least four, every assignment using an outside tag has conditional mean zero by translation. Every assignment inside $C$ has product one. For the two-group test the conditional mean is

```math
2-2\cdot4+4\cdot3=6 .
```

The signed weighted mean for this label and answer is therefore $`-6\cdot4^{-3t}`$ instead of zero. Three groups still give conditional mean six, since after removing a valid tag there are three remaining choices for a full injection of length three, in all six orders. Four groups give zero. This rules out the smaller tests in this family for the stated cancellation step. It does not establish optimal constants for the graph bound.

## Dependence on the number of observations

The same argument gives a direct resource comparison. Allow $`\ell`$ extra residuals in the decoder, selected successively from its transcript. Each edge term now observes at most $`p=\ell+2`$ tags, with affine span of size at most $`n=2^{p-1}`$ containing $w$. For a tag $u$ outside that span, an affine scalar function vanishing at all the observations and equal to one at $u$ exists by extending a linear functional on the space of translated tags. In detail, translate the first observed point to zero, set a linear functional to zero on the observed differences and to one on the translated $u$, then extend a basis. To use at most $p$ bits, write the conditions on the linear part as $`L(u+v)=1`$ for each observed $v$. The all-ones column is a linear combination of columns of this system and therefore a combination of at most $p$ basis columns. The constant term is fixed by the first observation.

With $n$ disjoint groups of size $`s+p+1`$ the same proof gives

```math
t \lt 2^{\ell+1}(2q+r+\ell+3).
```

The mean is a nonzero signed factorial over the integers for any finite $n$. In particular a bounded number of adaptive extra observations still requires linearly many paid rows, and bounded row budgets require at least logarithmically many extra observations asymptotically. Each extra observation costs a $`3t`$-bit tag and a $`2t`$-bit response. The argument needs only the shared reporting tag and the span bound for each term. No joint choice of the other tags across terms is required.
