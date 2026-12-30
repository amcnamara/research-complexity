# A dense matching projection whose positive lift cost changes

**Candidate for transfer.** One fixed deletion from the mixed array gives an old hull with a linear number of inequalities **in its own coordinates**. Appending a single sum of third products forces a logarithmic factor more on the positive side of every support difference. The number of labels is only of order the square root of the display dimension. The effect persists if all old entries except a bipartite array are compressed to one affine observation. On a common box, even the uncompressed old support is affine while the new scalar answer needs superlinearly many physical maxima.

This strengthens the comparison in [the historical dense result](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-faces/result.md). Its full old face count is **not** an upper bound on the number of inequalities needed for that problem. The new all-price cost comparison below is for specified projections. [Audit](audit.md) covers the laminar bound and cubic control. [Checks and provenance](checks.md) separates earlier claims, computational evidence and remaining gaps. Historical files here and there are pinned at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`.

## Statements

Use the mixed configurations of [the audit](audit.md), including every partial matching, every repeatable exit and every bit assignment. Take $m$ divisible by four and $p\ge2$ the largest power of two with $1100p\le m$. Put $`d=p^2`$. The new entry is always $`U=\sum_{i=1}^m x_i y_{i3}`$. There are $m$ summands and only one price on their sum. All maps below are fixed before the objective, independent of the representation used to answer it.

| Observation | Old ordinary inequalities | New positive inequalities with arbitrary cancellation |
|---|---|---|
| A coordinate deletion retaining a $p$ by $p$ array $M$ and $O(m)$ other entries | At most $d+31m$ | At least $`\log_2 B_p`$ after appending $U$ |
| The same $M$ and one fixed affine observation $A$ of the other retained entries | At most $d+2p+2$ | At least $`\log_2 B_p`$ after appending $U$, or replacing $A$ by $`A+2L^3U`$ |

Here $L$ is one polynomial-sized integer specified below and

```math
B_p=p!\prod_{j=1}^{p-1}(j!)^2,\qquad
\log_2 B_p=d\log_2 p-O(d).
```

Every display in the table has dimension $D=d+O(m)$ since the array alone contains zero and every unit vector. Thus **the old minimum positive cost is $D+O(\sqrt D)$ and the new minimum is at least $`(1/2-o(1))D\log_2 D`$**. Positive cost means the number of inequalities in an ordinary real lift of $R$ for a single identity $P+Q=R$ in the displayed coordinates, where $P$ is the target and $Q$ any nonempty polytope. The identity is equivalent to equality of scalar supports $`h_P=h_R-h_Q`$ on all real prices. Equations, affine projection, auxiliary dimension, unbounded fibers and the entire negative term are free. For the lower side of the old estimate, the common kernel of the inequalities in the equality space maps to zero since the image is bounded. Their rank therefore bounds the dimension of the image, at least $D$ by translation of $P$ into $R$. For the upper side take a singleton at zero for $Q$.

The [price-box proof](boxes.md) improves the new lower bound to

```math
\left(\frac{1}{2\log_2\varphi}-o(1)\right)D\log_2 D,\qquad
\varphi=\frac{1+\sqrt{5}}{2}.
```

It also charges binary maxima and repeated calls to fixed lifted polytopes in a single inequality. This stronger coefficient uses the upper bound theorem. The elementary face bound in the table stands separately.

## The fixed wiring and deletion

Use the [historical diagonal registers](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-faces/diagonals.md), changing the leaf signal from vacancy to **occupation**. We give the details since both the unused rows and the position of a copy in a path matter.

There are two sets of $p$ endpoint rows, indexed from zero. The $d$ array entries are all cross edges. At an endpoint the signal will equal the sum of incident array entries. At each dyadic block of size $`2^j`$ on either side, $j\ge1$, use $j+1$ binary digits for the count and $2j$ for the first moment relative to the start of the block. The parent count is the sum of child counts. Its moment is the sum of child moments plus $`2^{j-1}`$ times the right count. At a leaf the count is the signal and the moment zero. The root count on the left is $t$, and the two root moments sum to $S$.

Write $`k=1+\log_2 p`$. Use $k$ selector digits for $c$ and $2k-1$ slack digits for $w$, with $c+w=(2p-1)t$. Introduce one digit $r$ per distinct pair $a,b$ of selector digits to represent $ab$. Let $G$ be the sum of squares of all count, moment and slack residuals plus the penalties $ab-2ar-2br+3r$. Each penalty is nonnegative, zero precisely when $r=ab$. Use the digits $r$ to write $`c^2`$ linearly on this zero set. Define

```math
V=\sum_{a,b=0}^{p-1}(a+b)^2 M_{ab}-2cS+tc^2,\qquad
H=t(t+1)/2 .
```

Reduce squares of single bits. All three forms require only singles, pairs of distinct signals and the displayed array. The triangular expression has integral coefficients after expansion. On correct arithmetic, $V$ is the sum over selected edges of $`(a+b-c)^2`$.

**Budget check.** The trees and leaves use at most $`2p+2p\sum_{j\ge1}(3j+1)2^{-j}=16p`$ signals. At height $j$ the two equations involve at most $4j,7j$ digits respectively. Their squares need at most $`2p\sum_{j\ge1}65j^2/2^{j+1}=390p`$ pairs. The selector, slack and digit products add at most $`3k+k^2/2`$ signals. The slack square, digit penalties, $cS$, $H$ and $`tc^2`$ add at most $`8k^2+3k^2/2+4k^2+k^2/2+k^3`$ pairs. Using $k\le p$ and $`k^3\le8p`$ (check through $k=4$, then compare successive ratios) gives at most $23p$ signals and $510p$ pairs.

Allocate each signal a path of copy labels, one per incident pair plus one for an endpoint signal's row, with minimum length two. Use a distinct first port for each incidence, the first copy for an endpoint row. This fits because $2(23p)+2(510p)+2p\le1100p$. Pad with unused labels to $m$. Use the originally designated rows of each allocated label throughout.

* Link third to next second along every path except for the last step, which links the last two thirds. This covers each active third exactly once. No port is used twice.
* For each required signal pair link its designated first ports. Choose one as source and one as reader.
* Retain $M$, all the link indicators, all $`x_i,y_{ia}`$ and the first two products per label. For each row outside the links and array endpoints retain also a flag for one reference exit, different from its own at a port. This includes the spare rows. Drop all other coordinates. For the new mask append only $U$.

No configuration is removed. For example, an unused pair of rows can be secretly matched when neither has an observed exit. Conversely whenever none of a row's retained actions is selected it can take an unrecorded exit since at most two exits are observed there and $m\ge4$. Thus binary feasibility before computing the products means precisely a matching in the retained edges with at most one total recorded action per row, with arbitrary bits. This is a projection **after** the mixed row rules. Deleting coordinates on the raw triangular host first does not justify this dictionary.

## Why the old description is cheap

Take nonnegative entries for every retained edge, bounds $[0,1]$ on every bit and flag, and a capacity of one per row on the sum of retained edges and flags there. For each of the first two product entries $z=xy$ require the four numbers $1-x-y+z,y-z,x-z,z$ to be nonnegative. They are the joint probabilities of two binary variables with those marginals. Writing $\ell$ for the number of links, this uses at most

```math
d+\ell+2(m+3m+q)+q+8m\le d+31m
```

inequalities since $\ell\le3m/2$ and $q=9m/2$.

To see exactness, first realize the fractional array by a distribution of bipartite partial matchings. A fractional extreme point is impossible. A cycle of fractional edges permits alternating perturbations in both signs since it is even. Otherwise take a leaf-to-leaf path in a nonempty fractional tree. Both ends have slack because a fractional leaf has no incident unit edge. Again perturb in both signs. In this distribution the probability of usage at an endpoint is its incident sum.

For the remaining choices draw the paths $`y_{i1},x_i,y_{i2}`$, and isolated third flags. Join flags across retained links by inserting the link indicator between them. Attach any reference flag as a leaf to the flag on its unused port, or keep it isolated at a spare row. A first-to-first link joins at most two label paths. A second port can only lead to a **terminal** third flag, since there is no old product there. A third-to-third link is separate. Each component therefore has bounded size and at most one array endpoint, because that endpoint uses its first port for the array instead of a link. Attach the corresponding usage indicator as a leaf.

Adjacent exclusive choices with marginals $a,b$ admit the table $(1-a-b,b,a,0)$ by the capacity constraint. The other adjacencies have the four product probabilities. The tables glue on each tree by conditioning outward from the usage indicator, or an arbitrary root if none. For a parent state of probability zero take any conditional law. Use the already sampled array usages and condition the trees independently. Only one root per component has been prescribed, so correlations among the different usages cause no error. The resulting law on binary records has all the desired entries as expectations. This establishes the old description.

**Compression lemma.** For any fixed affine form $A$ of the retained non-array entries, the hull of $(M,A)$ needs only array nonnegativity, its $2p$ degree bounds and two affine inequalities. Indeed, given binary $M$, each component contributes to $A$ independently and depends at most on its one endpoint's usage. Both its minimum and maximum are affine in this binary indicator. Summing gives affine functions $l(M),u(M)$ on the entire fractional array. Over any fractional $M$, average the minimizing completions in a matching decomposition, and separately the maximizing completions. The two values are exactly $l(M),u(M)$. Mixing the two averages fills the interval, proving sufficiency. The constants follow from bounded local tables. If one component saw two prescribed usages, a local maximum could depend on their joint law, invalidating this deduction.

## An old price and one switch

Define an old affine penalty $`D_0`$ as the sum of the following terms.

1. At every linked row and array endpoint add one minus the own flag minus the sum of incident retained edges. At every other row add one minus the reference flag. Add all padding bits.
2. For each second port on a link and each source on a first-port link add $x+y-2xy$. Leave the first-port reader unbound. At each array endpoint instead add $1-x-y+2xy$.
3. For **every** third port add $x+y$.

Set $`D_1=D_0-2U`$. Both penalties are nonnegative integers on generators. For $`D_1=0`$ each third flag equals its bit. At every link both own flags agree, because coverage forces either their pair or both exits. Hence copy bits agree along each path. A source flag equals its bit, making the opposite first product the desired product of signals. At an endpoint $y=1-x$, so the bit records occupation. All remaining rows take their reference exits. This proves that $G,V,H$ can be read by fixed affine forms using one copy per signal and the reader products. Away from $`D_1=0`$ use those **same** affine forms regardless of consistency.

In contrast, $`D_0=0`$ forces all bits and third flags to zero. The array must be empty. Every link is paired, all endpoints take their own exit and all other rows use their reference exits. This is a unique mixed configuration. Its arithmetic data are the zero assignment, so $G=V=H=U=0$. Using vacancy in place of occupation would force an occupied array at this step.

Let $`r_0`$ count all entries of the full old display (without redundant readings). Choose

```math
L=2+\|G\|_1+\|V\|_1+\|H\|_1+(p+2)r_0 ,
```

where each norm sums the absolute coefficients of the affine form including its constant. Define $A$ and array prices $a$ by separating the array terms in

```math
A+a\cdot M=-L^3D_0-L^2G-LV+H,\qquad
a_{ij}=2L^3-L(i+j)^2 .
```

A constant can always be carried as an affine offset. The penalty uses bounded coefficients per entry. There are $O(p)$ residuals of coefficient sum $`O(p^2)`$ before squaring, and the remaining register expressions have polynomial coefficient sums. Since $m=O(p)$ one may take $`L=O(p^5)`$. The observation $A$ uses $O(m)$ non-array entries and $U$ uses $m$ products. The mask, old constraints and prices have $`O(m^2)`$ nonzeros and $`O(m^2\log m)`$ indexed bits. No extra label per array cell or independently priced third product is assumed.

Consider scoring by this old form plus $\lambda U$ and perturbing the old prices. At $\lambda=0$, any perturbation of **all** old entries of maximum norm at most $p+1$ leaves the unique empty configuration optimal. Indeed the loss $`L^3`$ dominates $`L^2\|G\|_1+L\|V\|_1+\|H\|_1+(p+1)r_0`$ even in comparison with the perturbed empty record. The scalar answer is affine throughout this full box, also upstairs in the full mixed display. On the slice varying only array prices it is zero with the chosen offset.

At $`\lambda_*=2L^3`$ change only the array prices to $a-z$. For $`\|z\|_\infty\le p+1`$ the objective becomes

```math
-L^3D_1-L^2G-LV+H-z\cdot M .
```

The first violated level among $`D_1,G,V`$ costs at least one unit before weighting. Later levels can have either sign off the intended face, but $\lvert G\rvert,\lvert V\rvert,\lvert H-z\cdot M\rvert\le L-1$ on generators. Hence each violation gives a strict loss against the empty record. With all three zero, precisely the empty array and all subsets of one anti-diagonal are possible, with their uniquely specified registers and row choices. For a nonempty matching its common sum determines $c$ and the slack fits the given digits. At zero size both selector and slack must vanish. Thus the scalar response on the slice is

```math
E(z)=\max_{c,\ T\subseteq\{(i,j):i+j=c\}}
\left(\frac{|T|(|T|+1)}2-\sum_{e\in T}z_e\right).
```

At each simultaneous rank array $\rho$ the winning arrays are the empty choice and all prefixes, as in [the audit](audit.md). Their differences span $d$ dimensions. In the folded coordinates $`(M,A+\lambda_* U)`$ this is a simplex facet exposed by $(a-\rho,1)$. Indeed the supporting equality gives the last coordinate as a function of the array, and the hull has dimension $d+1$ since a strict loser exists. All $`B_p`$ such facets meet at the same empty point. With $U$ separate or more entries kept the same priced faces remain distinct by their projected winners.

**One unit less.** On the convex hull of all rank arrays plus $`[-1,1]^d`$, each diagonal competitor of size $t$ scores at most $t$ by linearity and the prefix inequalities. At $`D_1=G=V=0`$ its occupied endpoints already contribute at least $2t$ to $U$, since each uses a distinct label with its third port bound. Reducing $`\lambda_*`$ by one therefore excludes every nonempty competitor. Excluded configurations cannot improve because $U\ge0$. The empty choice remains optimal for every $`\lambda\le\lambda_*-1`$ there. This test compares neighboring prices on this smaller domain. It gives no bound on the global complexity at the lower price.

## What survives cancellation

A fixed price exposes the sum of the two summand faces. If two prices give the same sum face, add any two winners at the first price. Optimality at the second forces both to win there as well. Reverse the prices. Thus the $`B_p`$ faces remain distinct on the positive side, for every choice of summand. Pull them back through an affine lift. Each nonempty lifted face is determined by the inequalities tight at a relative interior point, even in an unbounded polyhedron. With $b$ inequalities there are at most $`2^b`$ such masks. This proves both lower bounds in the table.

The logarithmic face count of each new projected hull is also **at most** $`d\log_2 p+O(d)`$. It suffices to count the new mask, since both compressions are its affine images. Represent each face by the sum of $d+O(m)$ generators averaging to its relative interior. Take an affine basis of the face and repeat one point to reach the common list length $s$, one plus the number of coordinates. A supporting equality at the average would hold on the entire basis. Distinct faces have disjoint relative interiors. The non-array sums, including the integer aggregate, use $O(m\log m)$ bits. Nonnegative integral array sums have total at most $ps$, giving at most $\binom{d+ps}{d}$ choices. This matches the leading log count, without an upper bound on new lift size.

The scalar maximum charge and error margin follow in [the box argument](boxes.md). The change in cost needs no labels from the answering representation. In particular none of the bounds would increase by repeating every hidden completion. They neither compare the two **full** problems' optimal all-price costs nor transfer to arbitrary computational models or exclude every polynomial budget.
