# Low defects after exact removals

**Confirmed.** For all sufficiently large $n$, one rational polytope with a polynomial printed lift works simultaneously for every restriction, decomposition, point and row parameter in the question. For the [pinned construction](https://github.com/amcnamara/research-complexity/blob/f7446a038483b1a4890f45354b97ecf59c1e0b1e/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/protection.md#L27-L49) with $r=7$ I get the bound

```math
\mathrm{VC}(\mathcal F)\le \sqrt{2(n+2nH+1)}
=O(n^{9/14})\le n^{2/3},
\qquad H=7\left\lceil(4/\rho^2)^{1/7}\right\rceil,
\qquad \rho=2^{-\lfloor\log_2 n\rfloor}.
```

The proof below counts tied maximizing points directly on the original price segment. An average over cuts saves a logarithmic factor in the codimension estimate. See [checks and prior exposure](checks.md) for the comparison with the pinned argument, executable evidence and limits of the review.

## Statement and order of choices

Write $`p_n(x)`$ for all singles and distinct unordered pair products of a binary word, and $`C_n`$ for their hull. Install $Z$ once. Take any finite interleaving of whole maximizing faces and real affine maps ending at exactly $`C_m`$ with $`n-\lfloor\log_2 n\rfloor\le m\le n`$. Apply the same prices and linear parts to $Z$, obtaining $`Z'`$. Allow any equality of nonempty polytopes

```math
Z'+Y=Q+S,\qquad S=\sum_j S_j.
```

The empty sum is the singleton zero. Each $`h_{S_j}`$ is computed exactly on all real scores by a finite directed acyclic graph of arbitrary signed real affine combinations and maxima, with constants and unrestricted sharing. Allow a free last maximum of $`L_j\ge1`$ outputs. Before it, $`B_{ji}`$ sums $`\binom f2`$ for all physical maxima of arity $f$ at height $i$, counting repeated slots. Height counts maxima along a longest such path, including paths from constants. The total budget is given below. Fix $`1\le h\le m`$ and one $`q\in Q`$. For $`A\subseteq[m]`$ with $`|A|\ge h`$, use price $`2h-1`$ on its singles, $-2$ on its internal pairs, and zero elsewhere. With $`D=n^2`$, the family in question is

```math
\mathcal F=\{A: |A|\ge h,\ h_Q(w_A)-w_A\cdot q\le D\}.
```

No lift hypothesis is placed on the terminal polytopes. All prices of the family use the same point. A different optimizer at each price would give defect zero everywhere.

## One lift in the original coordinates

Take all masks with zero singles and pair entries $`u_i v_j`$ between disjoint label blocks supporting two ternary vectors $`u,v`$ with at most $`2r`$ nonzeros each. Elsewhere set the entries to zero. The order on an unordered pair here puts the first block first. Both signs occur. Two padded lists of signed positions give at most $`J=(2n+1)^{4r}`$ masks. Put

```math
M=2^n,\qquad B=2^{\lceil\log_2(4n^2)\rceil},\qquad
G=8MB^3,\qquad N=2BG,\qquad K=2(D+1).
```

For each ordered mask pair $`U,V`$ take the following polygon or its degenerate image. Sum all these polytopes to give $Z$.

```math
P(U,V)=\mathrm{conv}\{K(2GiV-i^2U): -N\le i\le N,\ i\in\mathbb Z\}.
```

Here is an explicit lift. Start with $`x=y\in[0,1]`$. Repeat the following step with new variables $`\log_2(2N)`$ times.

```math
0\le z\le1-x,\qquad x'=x/2+z,\qquad y'=y/4+z.
```

At the endpoints a parabolic point with parameter $t$ goes to the points with parameters $`t/2`$ and $`1-t/2`$. Both endpoint maps are affine on the whole previous hull. Every intermediate image is a segment point between the endpoints, and the projection is convex. Induction gives exactly the normalized parabolic hull on the dyadic grid. Thus $`2Nx,(2N)^2y`$ represent the hull of $`(j,j^2)`$ for integer $`0\le j\le 2N`$. Substitute $`i=j-N`$ by an affine output on these two coordinates. Sum independent outputs in the source dictionary.

There are $`O(J^2 n+n^2)`$ variables, equations and inequalities in total, counting the readout. Each entry needs $`O(n)`$ bits, including the expanded output coefficients. Even dense printing uses $`O(n(J^2n+n^2)^2)`$ bits, polynomial for fixed $r$. The mask lists and fold equations can be generated in polynomial time in $n$. The restrictions chosen later never enter this description.

## What survives every tied restriction

Write $T$ for the composite linear part of the maps. Successive images and faces of a finite hull can be tracked on its original generators. Pull each price back through the preceding maps and retain all current maximizers. Translations add constants. Each terminal generator is extreme by its singles, so choose one surviving source word for each. This gives a set $X$ of density $`2^{m-n}\ge\rho`$. Its terminal values affinely span by the zero, singleton and two-element words. In particular $T$ is onto.

Split the labels into any two blocks. A rectangle of four chosen words $`(x,y),(x',y),(x,y'),(x',y')`$ has alternating correlation sum equal to the cross entries $`(x-x')(y-y')^\top`$ and zero elsewhere. When the two distances are at most $`2r`$, call this a witnessed mask. It is annihilated by every pulled exposure since the four words tie at each stage. Its image under $T$ is an alternating sum of four terminal binary correlations. Consequently every reading of this image by a row price is an integer of magnitude at most $B$, regardless of real coefficients or kernels in the maps. Indeed a single terminal generator scores $`2ht-t^2`$ for overlap $t$, of magnitude at most $`m^2`$.

Each polygon built from two such masks remains whole. At any exposure the maximizing face of a sum equals the sum of the maximizing faces, since individual nonnegative deficits add. Linear images commute with the sum. Induction therefore keeps the image of each such polygon as an actual summand of $`Z'`$. The witnesses can be chosen after the interleaving, since all mask pairs are already present.

### Rank on one cut

Use the [one-split estimate](https://github.com/amcnamara/research-complexity/blob/f7446a038483b1a4890f45354b97ecf59c1e0b1e/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/masks.md#L15-L41) with the two blocks of sizes $`a,b`$ covering all labels. Here are the details needed for simultaneous rank.

* In the first block take differences of distinct rows at distance at most $`2r`$ sharing a fraction at least $`\rho^2/2`$ of all columns in $X$. If their span has codimension at least $H$, choose $H$ coordinate axes independent modulo it.
* A Hamming ball of radius $r$ on those axes has size $`b_0\ge4/\rho^2`$ by choosing one position per equal group of axes. Average over centers and fixed complementary bits. Some ball retains density at least $`\rho`$ in its product with all columns. For a uniform column let $d$ count its marks in the ball. Then $`\mu=\mathbb E d\ge b_0\rho\ge2`$ and $`\mathbb E[d(d-1)]\ge\mu(\mu-1)\ge b_0^2\rho^2/2`$. Among fewer than $`b_0^2`$ ordered pairs there is a qualifying pair. Its nonzero difference on the independent axes is a contradiction.
* For each qualifying pair the short differences of its common columns also have codimension less than $H$. Otherwise average a ball on $H$ independent column axes. It contains at least $`b_0\rho^2/2\ge2`$ common columns for some choice, again impossible. Smaller blocks have the codimension bound automatically.
* Choose independent qualifying row differences. For each, choose independent short common column differences. Their outer products are independent by applying dual functionals isolating each chosen row difference. The rank on the cut is at least $`\max(0,a-H+1)\max(0,b-H+1)`$. Thus the missing rank is at most $`H(a+b)=nH`$.

### One bound across cuts

In the space of pair coordinates quotient by the span of **all** witnessed masks. Choose a basis of that quotient from the images of pair axes. In every cut at most $`nH`$ of these basis pairs cross, since the cut already has the rank just proved on its own cross coordinates. Each basis pair crosses exactly half the cuts, by flipping one endpoint. Hence there are at most $`2nH`$ basis pairs. This average uses one fixed basis even though different cuts may witness unrelated rectangles.

Allowing all $n$ singles as missing gives codimension at most $`c=n+2nH`$ in the source. As $T$ is onto, the span $W$ of the terminal mask images has codimension at most $c$ in the terminal space.

## Two small defects would force too many ties

Suppose two rows $`w,w'`$ in the family restrict independently to $W$. Choose two witnessed images, again denoted by $`U,V`$, with independent columns of readings. Exchange the two row names and the two masks as needed, then sign the first mask for a positive entry of largest absolute value and the other for a positive determinant. The corresponding polygon is present. Write

```math
\begin{pmatrix}wU&wV\\[0pt]w'U&w'V\end{pmatrix}
=\begin{pmatrix}a&b\\[0pt]c'&d\end{pmatrix},
\qquad B\ge a=\max(a,|b|,|c'|,|d|)\ge1,\qquad
\Delta=ad-bc'\ge1.
```

Use the actual price $`w(t)=(1-t)w+tw'`$ and put $`u(t)=w(t)U`$, $`v(t)=w(t)V`$. For $`1/8\le t\le1/4`$ we have $`a/2\le u(t)\le a`$ and $`|v(t)|\le a`$. The ratio $`R(t)=Gv(t)/u(t)`$ lies in $`[-2G,2G]`$ and increases strictly. For two parameters in this interval,

```math
R(t)-R(s)=\frac{G\Delta(t-s)}{u(t)u(s)},\qquad
R(1/4)-R(1/8)\ge\frac{G}{8B^2}=MB .
```

Continuity gives at least $`MB`$ distinct parameters with $`R(t)=j+1/2`$ for an integer $j$. Both neighbors $`j,j+1`$ lie in the installed range. At such a parameter the polygon score at index $i$ is $`K u(t)(2iR(t)-i^2)`$. The two neighboring vertices tie for the maximum. Calling their slopes along the price segment $`p_j,p_{j+1}`$ gives

```math
p_{j+1}-p_j
=K\big(2G(d-b)-(2j+1)(c'-a)\big)
=\frac{2KG\Delta}{u(t)}\gt10D.
```

### Where this difference must go

Translate both tied vertices by the **same** optimizer of the remaining summands of $`Z'+Y`$. Decompose the two maximizing points in $`Q+S`$. Each component is a maximizer at this price, even if neither decomposition is unique.

For any such winner $`q_*\in Q`$, put $`x=w\cdot(q_*-q)`$ and $`y=w'\cdot(q_*-q)`$. Both are at most $D$ by the common endpoint defect assumption. Winning gives $`(1-t)x+ty\ge0`$. The relative slope therefore satisfies

```math
-8D\le -D/t\le y-x\le D/(1-t)\le 2D.
```

The two winners of $Q$ can account for at most $`10D`$ of the difference. The two corresponding winners of $S$ must have strictly different slopes. This forces a breakpoint of $`h_S(w(t))`$ at that exact parameter. In fact the two supporting lines touch there, and taking the lower slope just to the left and the higher slope just to the right forces a strictly positive symmetric second difference. Extra terms in $Y$ cannot remove the discrepancy since the translating optimizer was held fixed. This also rules out the empty removal under the assumed independence.

### Accounting for reconvergence

On any common affine interval from the previous heights, the slots of each maximum at the next height are affine, including signed combinations, direct inputs and constants. An upper envelope of $f$ affine functions has at most $f$ pieces because the winning region of each form is an interval. Identical slots and isolated ties require no extra pieces. One physical gate thus adds at most $`f-1\le\binom f2`$ interior cuts. Taking the union at height $i$ costs a factor of at most $`1+B_{ji}`$ in the number of pieces, with paths from constants counted in the height. All consumers reuse that same partition. A last free envelope costs a factor of at most $`L_j`$.

The breakpoints of the sum occur in the union of the individual sets. The resulting upper bound is

```math
\sum_j\left(L_j\prod_i(1+B_{ji})-1\right)\lt 2^{n-1}=M/2,
```

contradicting the $`MB`$ distinct required breakpoints. In fact the exact argument works with an upper bound strictly below $`MB`$ and with $`f-1`$ per physical gate in the height sums. This strengthening uses exact support on the segment.

## Closing the dimension estimate

The restricted good prices span at most one dimension. Restriction to $W$ has a kernel of dimension at most $c$, so the original good prices span at most $`c+1`$ dimensions. If $s$ labels are shattered, project those prices to the singles and pairs of the $s$ labels. Singleton traces supply every single direction since $`2h-1\ne0`$. Two-element traces then supply every pair direction by subtracting the corresponding singles. Outside labels disappear in the projection, including those needed to make $`|A|\ge h`$. Thus

```math
s+\binom{s}{2}\le c+1.
```

As $`\rho\ge1/n`$, we have $`H\le21n^{2/7}`$ and $`2(c+1)\le88 n^{9/7}`$. The exponent in the opening bound follows, with $`n\ge88^{21}`$ sufficient. This conservative cutoff is only an explicit asymptotic witness.

## Scope for the slack question

Adding $Z$ to both sides of a supplied pair preserves the support difference. It can make low defects rare for every individual point even after the permitted restrictions and removals. A bound on a formulation's printed size alone would allow the entire common addition to be removed. For example, with no restriction, take $`Y=Q=\{0\}`$ and remove $`S=Z`$. At $`h=1`$ every nonempty set has zero residual defect and any $`n-1`$ labels are shattered. The graph budget excludes this example. A further test for [the slack problem](../../../../../../FRONTIER.md#2-can-a-common-lift-be-forced-to-reveal-incompatible-answers) needs a way to handle common additions specified by lifts, or a statistic of the difference that survives them.
