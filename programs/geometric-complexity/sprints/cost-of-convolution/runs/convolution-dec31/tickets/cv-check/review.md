# Independent review of the convolution test

This CHECK is linked to `cv-translate`. It covers only the [model and sections A–C of the historical transfer note](https://github.com/amcnamara/research-complexity/blob/7c990686a1fd97d7e9d01037c810354f34c901fd/programs/geometric-complexity/sprints/cost-of-convolution/TRANSFER.md#L5-L76) at `7c990686a1fd97d7e9d01037c810354f34c901fd`. The statement-only freeze preceded disclosure of the source. I had no prior exposure to the proof or a proposed verdict. I checked the pinned bytes by hand.

| Claim | Verdict | Scope |
|---|---|---|
| A, lines 30–44 | Confirmed | Equality of the signed answer with the closed indicator at every real parameter is equivalent to $`U(A)=C+W(B)`$ for the same presentation. |
| B, lines 46–54 | Confirmed | $`V(C)\le M(C)\le V(C)+2`$ over the reals. The stated bit and row accounting preserves polynomial-time generation from supplied explicit rational descriptions in either direction. |
| C, lines 56–76 | Confirmed | The unsigned incidence identity holds for every presentation, including incorrect ones. Inside incidences alone do not suffice. |

The same bounded lifts $A,B$ and affine maps $U,W$ are used at every real $x$. With $`d=\dim B`$ and $`D_x=\{(a,b)\in A\times B:U(a)-W(b)=x\}`$, the test is

```math
 (-1)^d\chi_c(F_x)=I_C(x),\qquad F_x=D_x\cap(A\times\mathrm{relint}(B)).\qquad (1)
```

Both minima count inequalities on both sides and allow free equations. The minimum $`V(C)`$ allows unbounded fibers with bounded images, while $`M(C)`$ requires bounded lifts satisfying (1).

## First adverse check

Take $`A=[0,L]`$ with $U$ the identity and project the closed triangle $`B=\{(u,v):u,v\ge0,\ u+v\le1\}`$ by $`W(u,v)=u`$. One endpoint has an edge above it, the other a vertex. Here $`d=2`$. In the relative interior the coordinate $v$ runs over $`(0,1-u)`$ and $`a=x+u`$ is forced. Thus

```math
 H_x=(0,1)\cap[-x,L-x],\qquad \chi_c(F_x)=-\chi_c(H_x).
```

For $`L=2`$ the strip gives the full open interval for $`0\le x\le1`$, including both ends. It gives a half-open interval on $`(-1,0)\cup(1,2)`$ and is empty elsewhere. The signed answer is $`I_{[0,1]}`$. Shorten to $`L=1/2`$ and set $`x=-1/4`$. Now $`H_x=[1/4,3/4]`$ and the answer is $`-1`$.

Independently, the three edges project to $`\{0\},[0,1],[0,1]`$ and the three pair intersections project to $`\{0\},\{0\},\{1\}`$. The triple intersection is empty. The alternating count including the empty sublist is

```math
 -I_{[-1,L]}(x)+I_{[0,L]}(x)+I_{[-1,L-1]}(x).
```

This agrees with both computations. Duplicating a row replaces its coefficient by $`-1-1+1=-1`$ for each fixed choice of the other rows. An always-tight row must be omitted or it pairs every term with its negative.

With $`W=0`$ and $`L=2`$, the whole open triangle contributes one over $`[0,2]`$. The incidence count there is $`1-3+3=1`$. For $`C=[0,1]`$ every nonempty face occurs throughout $C$, yet the answer also equals one at $`x=2`$. This checks the limitation in C.

## A. Sign and cancellation

Write $`R=U(A)`$, $`Q=W(B)`$ and $`q=\dim Q`$. The successive Euler counts used here can be checked on a subdivision into relatively open cells. A bounded relatively open convex cell of relative dimension $j$ projected affinely onto a relatively open image of dimension $h$ has nonempty relatively open convex fibers of dimension $`j-h`$. The product of signs is $`(-1)^h(-1)^{j-h}=(-1)^j`$. Add over cells, refining overlapping images, to justify changing the order of counting, including in a triple convolution.

The relative interior maps onto the relative interior. Openness on affine hulls gives inclusion. From the image of a relative interior point, extend a segment just beyond a different relative interior target and lift the segment. The target lift retains positive weight on the original relative interior point. This also handles a constant map by taking the original point itself. The closed first fibers are compact convex and contribute one wherever present. The open second fibers contribute $`(-1)^{d-q}`$, leaving $`(-1)^q`$ after normalization. Reflection comes from subtracting $`W(b)`$. Hence the left side of (1) is $`I_R\star((-1)^q I_{-\mathrm{relint}(Q)})`$, with $`\star`$ denoting Euler convolution.

To check the inverse directly, convolve $`(-1)^q I_{-\mathrm{relint}(Q)}`$ with $`I_Q`$. At zero the two signs cancel. A displacement outside the direction space has empty fiber. For a nonzero displacement in that space, take a parallel line meeting the relative interior. Write its chord as $`[l,h]`$ and orient the displacement as $`\delta\gt 0`$. The points counted on the line form $`(l,h-\delta]`$ if $`l\lt h-\delta`$ and the empty set otherwise. Each half-open interval counts as one open interval and one endpoint, giving zero just as for the empty set. This gives the unit at zero, also for a point image.

Consequently convolving (1) with $`I_Q`$ gives $`I_R=I_{C+Q}`$ since each nonempty closed decomposition fiber is compact convex. Convolving this equality with the inverse gives (1) back. The closed-factor remark on line 44 uses the **unsigned** closed count $`\chi_c(D_x)=I_{R+(-Q)}(x)`$. Keeping the prefactor of (1) on that closed count would retain $`(-1)^d`$.

## B. Two caps and the bit bound

A gives the two closed images with no change of rows, proving $`V(C)\le M(C)`$. In the reverse direction consider either supplied lift. On the affine space defined by its equations, the vector of $r$ slacks ranges over an affine subspace. Requiring the slacks to be nonnegative imposes exactly the original $r$ inequalities in these coordinates. Two preimages of the same slack differ by a direction along which any feasible point can move both ways indefinitely. The bounded visible image forces the linear part of the visible map to kill that direction. The affine map therefore factors through slacks, including its constant term.

Even if a single fiber contains both a free line and a ray modulo that line, capping the slack sum in the original variables would leave the line. Passing to slack coordinates removes it. Every remaining nonzero recession direction is nonnegative with positive coordinate sum. A finite cap on this sum bounds each coordinate, and a cap retaining one preimage of each visible vertex retains the whole image by convexity. For $`r=0`$ the image is a point. Each side therefore costs at most one additional inequality. This proves the upper bound without requiring that the original fibers be bounded.

**Explicit rational descriptions.** The affine equations for slacks and the factored map require only linear systems of polynomial dimensions in the supplied encoding. For each row, the product of the denominators has bit length at most the sum of their bit lengths. Ratios of minors have polynomial bit length since a determinant of order $k$ with absolute entries bounded by $H$ has magnitude at most $`k!H^k`$. This applies through the fixed elimination stages, including the affine offsets.

For the resulting integer system $`Es=f,\ s\ge0`$, take $H$ to be the maximum of one and the absolute entries of both $E$ and $f$. In the preimage face of a visible vertex, a point of minimum support has linearly independent columns of $E$ indexed by its positive entries. Otherwise a dependence permits opposite feasible perturbations. Moving one way to the first vanishing coordinate stays in the face by the face property applied with the opposite perturbation. This contradicts minimum support. For support size $`k\gt 0`$ a nonsingular row minor has absolute determinant at least one. Replacing a column by the corresponding entries of $f$ bounds each positive coordinate by $`k!H^k\le r!H^r`$. Empty support needs no bound.

Thus for $`r\ge1`$ the stated cap $`r\,r!H^r`$ uses $`O(r(\log(r+1)+\log H))`$ bits. The face argument certifies this single bound without listing any vertices. The optional tight-row accounting uses at most one rational linear programming test per row of the bounded description. Averaging witnesses for the rows that can be slack makes them simultaneously slack, so the equations and everywhere-tight rows give the affine hull for the dimension count. These metadata add no inequalities. The reverse conversion copies the closed descriptions. The bit audit concerns explicit input only and gives no encoding bound from the real minimum alone.

## C. Simultaneous incidences

Let $J$ omit all inequalities tight throughout $B$. A point of $B$ is in its relative interior exactly when all rows in $J$ are strict. Indeed, equality on a nonconstant supporting row prevents a relative neighborhood, and finitely many strict rows leave one in the affine hull. Remove the corresponding tight sets from the closed fiber $`D_x`$. For every $`I\subseteq J`$ the simultaneous intersection in that fiber is compact convex if present. Writing $`B_I`$ for the face where the selected rows are tight, the intersection is present exactly for $`x\in T_I=U(A)+(-W(B_I))`$. This includes $`I=\varnothing`$. With $`N_x`$ listing the nonempty sublists whose intersections are present, additivity gives

```math
 \chi_c(F_x)=\sum_{I\subseteq J}(-1)^{\# I} I_{T_I}(x)
            =I_{T_\varnothing}(x)-\chi(N_x).
```

No correctness premise enters the count. It covers empty intersections, a point $B$ and repeated labels. When (1) holds, A shows that $`x\in C`$ implies $`x+W(B)\subseteq R`$, giving every nonempty face incidence there. The collapsed triangle above checks why the outside parameters still matter.

Each $`T_I`$ is convex and uses a **common witness** for all selected equalities within one fiber. Intersecting the projected single-row domains would allow different witnesses. The expansion can index $`2^{\# J}`$ terms while charging the same original rows. The missing lower-bound step is to force many distinct original inequalities in every redesign. This check gives no verdict on subsequent work by the linked ticket.
