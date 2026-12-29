# Both supplied terms can require nearly linear maximum depth

**Decision for BRIDGE.** Even a rational summand with $2p+2$ inequalities can require maximum depth $`\Omega(p/\log p)`$ at polynomial comparison budget. The same holds on both sides after adding it to a two-by-two matching identity, on the original prices. This persists at unit absolute error on an integer box with $O(p)$ bits per entry. There is a matching upper bound for this example. Removing the addition restores depth one. Thus the lower bound concerns the depth of **specified terms**, with no inference about how cheaply one can represent their difference or choose a different pair.

## Accounting for one network

Take arbitrary real affine combinations and finite maxima in a DAG, signed reuse allowed. On paths starting at inputs or constants let $d$ be the maximum number of maximum gates. At level $i$, the maximum count ending at that physical gate, total the costs $`\binom{f_g}{2}`$ of the maxima of arity $`f_g`$ as $`B_i`$. Write $`B=\sum_i B_i`$. Allow even a free last maximum over $L\ge1$ outputs of that DAG. Paid alternatives can instead be included in $B,d$ with $L=1$. With separate networks use the union of their gates, taking the largest depth. The same budgets must serve every tested input.

On any affine line the output has an affine partition with at most

```math
L\prod_{i=1}^d (1+B_i)\ \le\ L(1+B/d)^d \qquad (1)
```

intervals, interpreting the depth-zero factor as one. Indeed take the common partition for all earlier levels. Affine computations add no knots. On each piece, two different affine slots cross at most once unless identical, in which case there is nothing to insert. Refinement for the whole level thus costs at most $`1+B_i`$ per piece, even with reconvergence. On a final piece each affine output is largest on an interval or an empty set. Hence the last maximum costs at most $L$ pieces. Shared endpoints and isolated ties do not require pieces by continuity. The final bound is AM–GM.

Suppose at successive integer parameters $`j=0,\ldots,M`$ with $M$ even the true values are $`s j^2+c_j`$, where $s\gt0$ and $`2c_j\le c_{j-1}+c_{j+1}`$. This includes **any convex addition** sampled on the line. With pointwise absolute error $e\lt s/2$, the output second difference at each interior sample is at least $2s-4e\gt0$. Each open interval $`(2i,2i+2)`$ for $`0\le i\lt M/2`$ therefore contains a breakpoint. These intervals are disjoint. Consequently

```math
1+M/2\ \le\ L\prod_{i=1}^d(1+B_i).\qquad (2)
```

At $e=s/2$ the strict argument can fail. Interpolate the even-index quadratic samples lowered by $s/2$. This gives error exactly $s/2$ at each sample and no knots inside these open intervals. Larger known tolerances can be tested by increasing $s$ for supports. No derivative of an approximation, randomness, relative error assumption or input-dependent choice of list is used.

## A folded lift

Set $`M=2^p`$ for $p\ge1$. Use the convex hull $`P_p`$ of $`(i,i^2)`$ for $`0\le i\le M`$ integral. Start with $`x_0=y_0\in[0,1]`$. At each of $p$ steps, writing the old coordinates as $x,y$, use

```math
0\le u\le 1-x,\qquad x'=x/2+u,\qquad y'=y/4+u .
```

The lower endpoints give the left half of the next normalized polygon. The upper endpoints take a normalized vertex $`(t,t^2)`$ to $`(1-t/2,(1-t/2)^2)`$. Both endpoint maps are affine on the entire previous polytope. Every intermediate point lies on its endpoint segment, and the projection is convex, proving exactness by induction. Output $`(Mx_p,M^2y_p)`$. This is the dyadic case of the known cyclic polygon lift cited below.

Use prices $u,v$ on the two edges of a fixed row of the bipartite perfect matching graph $`K_{2,2}`$. Other edge prices are free inputs. Map $`(i,i^2)`$ to $`(i,(M-1)i-i^2)`$ on just those two coordinates, zero elsewhere. Denote the result by $H$. Its two projection rows and the initial scaling use $O(1)$ nonzeros with $O(p)$ bits each. The $2p+2$ inequalities, $O(p)$ equations and $O(p)$ variables have constant-size local coefficients. Even the output scalings can be wired by $O(p)$ doublings and additions in equations. Sparse indexed length and printing take $`O(p\log(2p))`$ bits and polynomial bit time. If a template needs nonnegative projected coordinates, translate both terms. The added linear score changes no second difference.

Let $A$ be this perfect matching segment. Take $Q=H$ and $R=A+H$. The latter adds an interval variable and two inequalities to the lift, with constant-size incidence entries. On the price line with all other prices zero and

```math
(u,v)=s(2j-M+1,1),\qquad j=0,\ldots,M ,
```

the score on vertex $i$ of $H$ is $`s(2ji-i^2)=s(j^2-(i-j)^2)`$. The support is $`s j^2`$ with unique index $j$. The matching term is $`\max(u,v)`$. Both edges win, with both matchings tied at $j=M/2$. The changing shadow uses precisely the competing row, and the same test works on a row with two ordinary exit choices. These are two coordinates already read by the control. The [full two-port identity](../signed-control/control.md) at ae677341eb9e092af2cb086af7c35bee166b5ec8 permits the same addition on two exit prices. Its matching primitive and lift costs stay separate. Only the small matching here is needed to make **both ordinary lifts** cheap.

Take integer $s=3$ for unit error and box radius $`3(M+1)`$. Both outputs individually satisfy (2), including in a shared network computing both, and after any further convex additions to either. A free last list of polynomial length cannot change the order. For polynomial $B,L$ in $p$, (1)–(2) require depth $`\Omega(p/\log(2p))`$. For a linear budget $B=O(p)$, AM–GM even requires $`\Omega(p)`$ since $`d\log(1+O(p)/d)=o(p)`$ if $d=o(p)$. The exact same lower bound applies to any representation valid on all reals. An error bound only on the **difference** gives no such requirement on the two terms.

For every objective the maximizing points in a sum are exactly the images of the product of the two maximizing faces, by additivity of deficits. For the fold choose both endpoints when tied, including the entire intervening segment. The recursive vertex test below retains both branches. This describes every maximizing generator and hence its convex hull. A scalar network need not enumerate the generators or return a unique decomposition. At the zero objective all points win.

## Attainment with signed binary gates

Write $`S_j(X,Y)=h_{P_j}(X,Y)`$. Feed $`X=u+(M-1)v`$ and $Y=-v$ to $`S_p`$. At level $j\gt0$ set $`D=2^j`$ and $`h=\max(0,X+DY)`$. Then

```math
S_j(X,Y)=D h+S_{j-1}(X-2h,Y),\qquad S_0(X,Y)=\max(0,X+Y).
```

For $`i\le D/2`$ the reflected index $D-i$ improves the objective by $`(D-2i)(X+DY)`$. Hence when $X+DY$ is positive reflect the winners of the smaller problem, when negative keep them, and when zero take the union. The midpoint coincides. Computing the recurrence directly uses $p+1$ binary comparisons and $`O(p^2)`$ additions or subtractions with reused doublings, also valid on all real inputs.

One can batch $r$ consecutive folds at constant maximum depth. Consider their map to the updated $X$ and accumulated offset, leaving $Y$ unchanged. Each branch prefix gives a state $`(\sigma X+bY,cX+d'Y)`$ with $`\sigma=\pm1`$ and integer coefficients of $O(p+\log p)$ bits. Indeed the update changes the first slope only by a sign, $b$ by reflection and addition of at most $2M$, and the offset by $D$ times the current hinge. There are fewer than $`2^r`$ potential hinge lines $`X=kY`$ over all prefixes, with $k$ integral of $O(p+\log p)$ bits. Enumerating the prefixes is local to a block.

On each half-plane $`Y=\pm z`$, $`z\ge0`$, each continuous output is a linear form plus a sum of integer multiples of $`\max(0,X-k'z)`$. Sort the candidate knots at $z=1$, use the left affine form, and at each knot add the change of slope times that hinge. Integrality of knots and branch coefficients gives the stated bit bound. Homogeneity extends this to $z\gt0$ and continuity to $z=0$. Evaluate the two half-plane formulas at $`z=\max(0,Y)`$ and $`z=\max(0,-Y)`$, add and subtract the seam formula once. This works for every sign, including zero. The two rectified inputs can be shared across blocks. Within a block all hinges are parallel in the DAG. Signed recombination and summing the accumulated offsets cost no maximum levels.

For $`r=\max(1,\lfloor\log_2 p\rfloor)`$ this costs $`O(1+\lceil p/r\rceil)`$ maximum depth and $`O(1+\lceil p/r\rceil 2^r)`$ physical comparisons. Binary additions and subtractions with zero implement each signed coefficient by $O(p)$ gates. Gate indices cost $`O(\log(2p))`$ bits each. Enumeration, sorting and evaluating the slopes take polynomial bit time. At integral prices of bit length $b$ the intermediate values need $O(b+p+\log p)$ bits by the true prefix formulas and the polynomial-length recombination within one block. Matching adds two edge sums and a maximum, then one addition, with the whole polygon shared. This attains the depth scale in (2) under a polynomial size allowance.

## Comparison and replay

* [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) give the $`2\lfloor\log_2(n-1)\rfloor+2`$ inequality bound for the consecutive cyclic polygon, using [Kaibel and Pashkovich, Theorem 2](https://arxiv.org/pdf/1011.3597#page=6). I use their lift principle in normalized coordinates. The small lift itself is prior work.
* [Telgarsky, Lemmas 3.2 and 3.6](https://arxiv.org/pdf/1602.04485#page=8) count univariate pieces for semi-algebraic gates. [Yarotsky, Proposition 2](https://arxiv.org/pdf/1610.01145#page=7) constructs deep dyadic square interpolation. Here the support recurrence is exact globally. The convex-addition margin and the two supplied matching terms are the comparisons of interest.
* This tests the missing conversion identified in [FACE](../face-transfer/directions.md) at be060ebd61fe5310eb9156d82b0eb2715928a859 and the [supervisor box argument](../../reports/2026-12-29-192116-depth.md) at 720ed8d2bb853df6ec8e6e18545bbf2205740073. Their correlation restrictions are separate arguments. A single polygon can become a point on such a restriction.
* The offline semantic searches included “parabola polygon extension”, “shallow signed computation” and “maximum depth support”. Title and two-way citation checks included arXiv 1401.8138, 1011.3597, 1602.04485 and 1610.01145, with DOI 10.1007/s00454-015-9682-1, `10.1007/978-3-642-20807-2_23` and 10.1016/j.neunet.2017.07.002 where matched. The PMLR paper was indexed under an arXiv DOI. S2AG CS 2026-11-10 has restricted years and fields, Crossref links are through 2026-07, arXiv snapshot 316 has updates through 2026-12-29. The first preprint returned only two S2AG citations and no outgoing references in that slice. I checked the primary statements online. Editions and priority remain open.

Run `python3 -B folds.py` here. It checks direct maxima, all tied indices, rational inputs, blocked formulas across both half-planes and the grid gaps. Counts were 2808 directions, 564 ties, 7731 blocked values and 2008 second differences. [Curvature.lean](Curvature.lean) checks the vertex score, strict margin over the reals and the distinct interior knots given the affine interval property. From the root run

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Curvature.lean")
```

All three `#print axioms` lists contain only `propext`, `Classical.choice` and `Quot.sound`. The circuit partition induction, lift and batching are human proofs. These are author checks.
