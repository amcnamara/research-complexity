# Replacing exceptional columns at the same integer width

This is a sufficient test on whole optimal faces for **all** values in the remaining interval. The first step gives the exact eventual price if only scalable types may be used in a given binding coordinate. The second step allows arbitrary exceptional types when that price misses. Neither step requires saturation of an integer lattice or full rank. Both apply before any choice of decoder. A [restricted control](#why-the-inequality-is-strict) attains the threshold with a gap.

## Signed counts give the scalable price

Use a fixed admissible optimal profile in [the finite comparison](../sb-residues/faces.md) with binary entries. Fix one binding axis and let $G_1,\ldots,G_m$ be its groups of tight labels, including singletons. Every scalable type $S$ contains all or none of each $G_i$. Write

```math
v(S)=(1,\mathbf 1_{G_1\subseteq S},\ldots,\mathbf 1_{G_m\subseteq S}),\qquad
L=\sum_{S\ {\rm scalable}}\mathbb Z v(S),\qquad
P=L+\sum_{i=1}^m\mathbb N e_i .
```

Here $\mathbb N$ includes zero. The $e_i$ add slack to individual group loads and leave length unchanged. Signed coefficients in $L$ are important. They amount to a group relaxation, cf. [Hoşten and Thomas, v1, Definition 2.6](https://arxiv.org/pdf/math/0106031v1#page=4). We prove the lifting needed for the actual alphabet and simultaneous decoder below.

Let $g$ be the gcd of the lengths of the optimal vertex blocks on this axis. Thus $(g,\lambda g\mathbf 1)\in L$ by Bézout. For each $0\le s\lt g$ put

```math
u_s=\min\{k\in\mathbb Z:(s,k\mathbf 1)\in P\},\qquad
U(h)=\lambda(h-s)+u_s \quad(h\equiv s\bmod g).
\qquad (1)
```

For a direct certificate choose nonnegative real prices $w_\ell$ on labels with sum one, supported on tight labels, and write $w(S)=\sum_{\ell\in S}w_\ell$. Require $w(S)\ge\lambda$ on **all** allowed types. Such prices exist by finite linear programming duality for the minimum maximum load. Indeed the dual maximizes the minimum type price over probability vectors on labels. Complementarity follows by averaging against any optimum. A label slack anywhere has price zero, and every scalable type has price exactly $\lambda$. Thus on $L$ the load weighted by $w(G_i)$ equals $\lambda$ times length. In particular $\lceil s\lambda\rceil\le u_s\le s$, using $s$ copies of any scalable type for the upper bound.

**Claim.** For all sufficiently large $h$, the least local maximum width with scalable columns alone is $U(h)$. A list realizing it can be chosen to admit a common report of $U(h)$ bits in this coordinate.

Necessity follows from the actual list and slack, subtracting $(h-s,\lambda(h-s)\mathbf 1)\in L$. For sufficiency fix a signed witness for each $s$ in (1). Make a block $D$ by adding one whole block of every optimal vertex. Its length $d$ is a multiple of $g$. It includes every scalable type, gives a strict integer margin at each nontight label and distinguishes every pair of different groups. Between groups either direction of distinction occurs, since their loads agree.

Add $\lfloor(h-s)/(2d)\rfloor$ copies of $D$ to the signed counts. These counts are now nonnegative for all sufficiently large $h$. The remaining length is a large multiple of $g$, fillable with vertex blocks by the [elementary residue argument](../sb-residues/faces.md#adding-enough-optimal-blocks). This gives the desired tight loads including slack. All nontight labels are below the bound by a margin tending to infinity. For the decoder, each group has one common side of length at most $U(h)$. Distinct groups have unions exceeding $U(h)$ by a margin tending to infinity. The [separate-array lift](../sb-residues/faces.md#lifting-the-separate-arrays) applies after the following adjustment if tight group loads differ.

Reserve the signed witness plus **a fixed number** of copies of $D$ sufficient to make it nonnegative as the base. Every group has identical sides throughout this fixed base, hence its base bits equal its individual load. All other columns are optimal blocks and give equal group loads, arbitrarily large separations and arbitrarily large slack at nontight labels. This is exactly the situation of the lift. The base need only be bounded independently of $h$ since the margins diverge. Taking the largest of finitely many thresholds suffices.

For example, if integer prices $a_i$ on groups and $B$ on length have

```math
L=\{(s,z)\in\mathbb Z^{m+1}:\sum_i a_i z_i=Bs\},
\quad A=\sum_i a_i\gt0,\quad B/A=\lambda,\quad a_j=1 ,
```

then $U(h)=\lceil\lambda h\rceil$ at every large size. Put the whole integer excess $A\lceil\lambda h\rceil-Bh$ into slack $e_j$. This example uses the equality of integer sets, stronger than equality of real spans.

## A four-column lower bound on any failure

For each group consider any four allowed types $S_1,\ldots,S_4$ whose traces there are pairwise incomparable and each contain and miss at least three labels of that group. For this tuple define the charge

```math
\gamma(S_1,\ldots,S_4)
=\max_w\sum_{j=1}^4 (w(S_j)-\lambda)
```

over the price certificates above. Let $\eta$ be the minimum over all the groups and such tuples, with empty minimum $+\infty$. Any one price certificate lower bounds the charge of a fixed tuple. Prices may differ between tuples.

**Residue test.** At the actual global width $K$ of a sufficiently large alphabet, consider an optimal profile attaining that width. On a binding axis with a large group, either of the following suffices.

```math
K\ge U(h)\qquad\text{or}\qquad K-\lambda h\lt\eta .
\qquad (2)
```

The first alternative allows a complete replacement on this axis. For the second, every width-feasible list has total excess over $\lambda h$ at prices $w$ at most $K-\lambda h$, and every summand is nonnegative. The list therefore lacks each forbidden tuple, by using its own maximizing prices. In the [parent deletion proof](../sb-residues/faces.md#removing-scalable-blocks) all intermediate traces survive on the bounded base, so the [incomparable trace test](../sb-residues/traces.md) and lift give the desired array at width price.

In particular, **for every residue on this axis** it suffices that

```math
u_s-1-\lambda s\lt\eta\quad\text{for each }0\le s\lt g .
\qquad (3)
```

Indeed failure of the first alternative implies $K\le U(h)-1$. One may replace $u_s$ in (3) by any certified upper bound. Equivalently, if $L$ is smaller than its real span intersected with the integer lattice, the extra rounding cost need only be compared with the charge of four columns. This does not require proving that every allowed column can be replaced on its own.

Apply (2) independently in the binding axes of the **same** width-winning profile. For small groups the [five-label result](../sb-residues/four.md#two-ways-to-make-the-residual-price-exact) suffices without (2). Nonbinding axes can absorb a label header. All chosen columns are allowed in that profile, so these replacements remain a cover. The supplier uses the first covering label, the observer sends a row number, and a single reader selects the public array by axis. Thus if at each sufficiently large size one width-winning profile passes in every necessary axis, $Q=K$ eventually.

## A nontrivial integer residue

Here is an algebraic check at $\lambda=17/36$ in the open interval. It is a **single-axis family** and cannot extend to an optimal four-axis profile. It tests the difference between (2)'s alternatives.

Divide 32 labels into $C,F,R,N$ of sizes $6,4,4,18$. Price each label at one unit except those of $F$ at two, then divide by 36. Use all ordinary types of the following form, taking arbitrary subsets of the stated sizes.

```math
|S\cap C|=c\in\{0,6\},\quad
|S\cap F|=f\in\{1,2\},\quad
|S\cap R|=r\in\{0,3\},\quad
|S\cap N|=17-c-2f-r .
```

They have price 17 in integer units. Include an exception with counts $(0,2,2,12)$ and four more with counts $(3,2,2,9)$, using the four stars of the complete graph on four vertices on the six labels of $C$. All exceptions cost 18. Close upward. Choose the larger value independently for $c,f,r$ with probabilities $17/36,8/9,17/27$, respectively, and choose uniformly at the resulting sizes. Every label then has load $17/36$. Hence the ordinary columns are exactly the scalable ones, all labels are tight, and the only nonsingleton group is $C$.

The ordinary lattice in collapsed coordinates is exactly the integer price equation with the added congruence that total load on $R$ be zero modulo three. Indeed swaps inside $F,R,N$ give every difference of unit vectors within each part. Holding the other counts fixed, changing $c,f,r$ separately gives one collapsed $C$ against six $N$, one $F$ against two $N$, and three $R$ against three $N$. With any one ordinary column to supply the length, these differences generate every indicated vector.

Put $\Delta=36K-17h$. For an ordinary replacement, slack on $R$ must have sum congruent to $4K$ modulo three. Its least possible sum is $K\bmod3$ in $`\{0,1,2\}`$. The rest of the excess can always be spent on one $N$ label. Thus (1) fits if and only if $\Delta\ge K\bmod3$. Whenever it fails at a feasible width we have $\Delta\le1$. Four incomparable intermediate columns would need at least four units of excess. The second alternative of (2) therefore handles every miss.

For $h=55+108d$ and $K=26+51d$ we have $\Delta=1$ and $K\bmod3=2$. The first alternative actually fails. Using the one exception $(0,2,2,12)$ leaves the price equation and congruence exact. Signed counts for the remainder lift as above for all large $d$ along this progression. To see that the witnesses are bounded modulo blocks, subtract whole equal-load blocks according to the residue of $h-1$ modulo $g$, as in (1). This achieves the rounded local width with an exception.

Why this is only a test of the arithmetic is also checkable. For any 15-label type on another axis one can choose an ordinary type intersecting it in at most three labels. The [count check](replacement.py) minimizes intersections inside each part by taking unused labels first. All 175 count patterns fail the necessary overlap of seven. Each other axis needs a 15-label type at these loads since $32\lambda\lt16$.

## Why the inequality is strict

Use the [restricted binary example](../sb-residues/restriction.md) with four groups of four ordinary labels and a group $C$ of 16 pair tags. Use three copies each of four tags and two copies each of the other two. Give the ordinary labels unit prices and the six tags half a unit each, divided equally across copies. The total is 19, the ordinary omissions cost three and the exceptional omissions cost $5/2$. The optimum is $\lambda=16/19$. The ordinary omissions realize equal loads using each of the 16 regular omissions once and the full tag omission three times. Their positive prices force all tight labels and only $C$ is nonsingleton. Intermediate columns obtained by shrinking a full tag omission add at least three tags of price at least $1/6$ each. Shrinking a regular omission cannot split $C$. Thus every intermediate column costs at least half a unit of excess, including all supersets of exceptional columns. The four exceptional columns give the four stars. They incur two units of excess in total.

At $h=19d+7$, width $K=16d+6$ leaves exactly two units. The parent forces those four columns, so this also upper bounds their charge for **every** dual price vector in the normalized units by $2/19$. In this restricted axis $\eta=2/19$. Scalable columns alone need width $K+1$. Indeed, omitting each label $3d+1$ times takes at least $3d+1$ copies of the full tag omission and at least $4d+2$ regular omissions in each group, too many. Reducing the requirement to $3d$ is feasible. Thus $U(h)-1-\lambda h=\eta$, and the bit penalty really occurs. This example has a different dimension and imposed demands. It supplies no unrestricted gap.

## Checks

[Replacement.lean](Replacement.lean) checks the dual excess calculation on a sublist and the integral residue implication. [replacement.py](replacement.py) checks the interpolation example, its projection failure, and the restricted threshold. The lift, lattice generation, and use of the parent decoder theorem are hand arguments.
