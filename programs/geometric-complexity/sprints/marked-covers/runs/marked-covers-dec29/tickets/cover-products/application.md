# One preferred hyperbolic filling preserving the ring on every small cover

**Result.** Give an oriented based knot plat of literal unmarked size $M$ and fix $`c\gt0`$. Set $`k=\max(5,\lceil c\log M\rceil)`$. From the plat alone, print one knot diagram and its preferred $1/15$ filling, a closed hyperbolic integral homology sphere. Compare with the **preferred** $1/15$ filling of the input. The same equivariant dictionary on top labels works for all of the following at once.

* It matches all covers through degree $k$, with labeled fibers, every sheet map and every prescribed based evaluation at the translated marks.
* On each matched cover it identifies the graded cohomology rings over every $`\mathbb F_p`$ for $`p\le k`$ prime. The identification commutes with **pullback** along arbitrary maps over the base, including maps whose degrees vanish in the field. It preserves oriented triple pairings separately on every connected component.
* The supplied five-sheet class in the [archived presentation](../planted-orbit/source.md) goes to the specified output class. The other classes correspond in both directions, with their own rings and maps.

In fact the main choice below works over $`\mathbb Z/n`$ for **every** $`n\ge 2`$ dividing $`\mathrm{lcm}(1,\ldots,k)`$. The construction is deterministic and polynomial in literal input size for each fixed $c$. It does not require listing the covers, computing their rings or deciding whether an alternative exists.

## Parameters of the actual printer

Use an integer cutoff $`h\ge k`$ of order $`O(1+\log M)`$. One may take $h=k$ when supplied. Otherwise fix an integer $C$ dominating the coefficient after conversion to base two and use $`h=\max(5,C\lceil\log_2 M\rceil)`$. This works even when the specification of a real $c$ gives no rounding algorithm. Fix it before any word list or action is provided. Set

```math
E=\mathrm{lcm}(1,\ldots,h),\qquad
A=\mathrm{lcm}\{r:1\le r\le h,\ r\text{ odd or }r\le h-2\},
\qquad D=2E,\qquad P=AD .
```

For just the requested fields one may use $`D=\mathrm{lcm}(4,\{p\le h:p\text{ prime}\})`$ in the same formula. Either choice is fixed for the entire output. At $h=5$, $A=30$ and the two choices of $P$ are $3600$ and $1800$, respectively. These are sufficient parameters for this specific printer. No minimality claim is needed.

The internal inputs below are pinned at `b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1`. Use [the reflected rows](../one-filling/proof.md) and [their literal printer](../one-filling/filling.py) with parameter $P$. For $m$ input pairs and $t$ signed letters, stabilize to $`b=\max(m,4)`$ pairs with the rightmost curls, giving $L=t+b-m$ letters. Add idle slots in the $4(L+b)-1$ rows. A prefix slot of original exponent $`e\in\{-1,0,1\}`$ gets $4P+e$. Its originally empty reflected partner gets $`(2e-4)P`$. Each empty central slot gets $-2P$ or $-4P$. Consequently in **every** slot, writing $a$ for output and $e$ for original including zero, we have

```math
2P\mid a-e .
```

The extra factor two here comes from the row formulas. For an arbitrary substitution specified only modulo a half-twist period one would need to ask for $2AD$.

The cited geometry proof applies to this positive even $P$. Its $`2P+1`$ reflection colors certify bridge number $b$. With $4(L+b)-1$ physical rows the bridge distance is $`\lceil 2(L+b)/(b-2)\rceil\gt 2`$ by Johnson–Moriah, Theorem 1.2. Jang, Corollary 1.5 gives the hyperbolic knot exterior. The meridian is exceptional and has distance $15$ from the requested slope, above the Lackenby–Meyerhoff bound of eight. The filling kills the meridian generator in integral first homology on both input and output, so both are integral homology spheres. Only the output needs the geometry promise.

There are at most $24Pb(L+b)$ actual crossings. The factorial valuation bound $`E_{2u}/E_u\mid\binom{2u}{u}`$, where $`E_j=\mathrm{lcm}(1,\ldots,j)`$, follows by counting the largest new power of each prime in $`(u,2u]`$. Iterating on powers of two gives $`E\le 2^{4h}`$. Thus $`P\le 2E^2\le 2^{8h+1}`$. A signed index costs $`O(\log(2+b))`$ bits. Computing the parameters by integer arithmetic and printing all crossings and caps costs polynomial time even with the counters charged. The polynomial can be large. [window.py](window.py) passes these parameters to the literal printer. Any additional word translation is charged to the actual written words.

## A common link exterior, including the surgery core

Put one crossing circle $`U_i`$ around the two strands at a straight subinterval of each slot in the stabilized original diagram. Use pairwise disjoint balls, away from the top meridians and their based paths. The spanning disks meet just those two strands transversely. Call the original knot $K$ and use the exterior of $`K\cup\bigcup_i U_i`$ as $X$. Take the original positive meridians and zero-linking longitudes on all tori. The circles are unlinked. Write $`w_i=\mathrm{lk}(U_i,K)`$, so $`w_i^2`$ is zero for opposite strand directions and four for equal directions.

On each circle replace its meridional filling by $`\mu_i+d_i\lambda_i`$, choosing the sign of $`d_i`$ to insert the prescribed $`(a_i-e_i)/2`$ full twists. In particular $`P\mid d_i`$. Cutting the exterior of the unknot on the disk with boundary $`\lambda_i`$ and twisting identifies this filling with the original ambient sphere with the strands twisted. In the convention counting a right-handed full twist as positive, a twist count $u$ requires $`d_i=-u`$, since a Rolfsen twist adds $u$ to the reciprocal surgery coefficient of the circle and removes it at zero. See [Kegel and Truöl, v3, §2, Lemma 3](https://arxiv.org/pdf/2512.14589v3#page=3). Reversing the sign convention reverses the conversion from printed letters to $u$. The following calculation uses the signed **slope** coefficients.

The preferred surgery on $K$ also changes in these coordinates. In the abelianization of the link exterior, free on meridians, the longitude classes are $`[\lambda_i]=w_i[\mu_K]`$ and $`[\lambda_K]=\sum_i w_i[\mu_i]`$ by linking. After just the new circle fillings we get

```math
[\mu_i]=-d_i w_i[\mu_K],\qquad
[\lambda_K]=-B[\mu_K],\qquad B=\sum_i d_i w_i^2 .
```

The meridian and the orientation along the knot are unchanged. Hence the primitive zero-linking longitude in the new sphere is represented by $`\lambda_K+B\mu_K`$ on the old torus. In the original filling basis $`\alpha_K=\mu_K+15\lambda_K,\ \beta_K=\lambda_K`$, the new preferred filling slope is

```math
\alpha'_K=(1+15B)\mu_K+15\lambda_K
          =(1+15B)\alpha_K-225B\beta_K .
```

This is primitive, for example $`(1+15B)(1-15B)-(-225B)B=1`$. Its determinant against the old slope is $-225B$, a multiple of $P$, also when the sum cancels. Holding the two old coordinates fixed would generally fill the wrong slope. This is the simultaneous version of the [single-circle computation](../../reports/2026-12-29-160405-alignment.md#the-two-slopes-that-change) at `7fecca1d2b57e85230341ed154f57f7536a72b3e`.

## Which cycles and which dictionary?

Every action on either closed filling has trivial sign because its first homology is zero. A cycle of even length in an even permutation must leave room for a second even cycle. Thus **each** cycle length is a divisor of $A$ on all allowed fibers. In particular this holds for the image of every $`\beta_i`$ on the common exterior, including $`\beta_K`$.

Apply the [comparison proof](comparison.md) with $A$ in place of its universal $E$. For clarity, this replacement only uses actions already extending across one side or the other. On either restriction the image of $`\beta_i`$ has order dividing $A$, each changing determinant is divisible by $AD$, and the old-slope coefficient is one modulo $AD$. Thus the meridians impose equivalent relations on these actions in both directions. In any common cover each lifted circle determinant is $`d_i/r`$, and each lifted knot determinant is $`-225B/r`$, with $r$ the length of the **particular** boundary cycle in question. All are multiples of $D$. The local triple argument and the transfer argument now give exactly the advertised rings and naturality.

The induced dictionary on actions is the old one. Disk twists preserve the based top loops. Those loops generate because propagation gives the remaining Wirtinger arcs and the filling adds only a relation. Each rightmost stabilizing curl adds the forced new upper label equal to the old last lower label, and restriction undoes it. All top labels then stay fixed. By [the framed path computation](../framed-period/period.md), the multiple of $2A$ in every slot preserves the based preferred longitude and the actual label permutations on retained cuts, including sites of idle slots and negative letters. Print old top words unchanged and use the corresponding cuts for old arc words as in [the planted dictionary](../planted-orbit/applications.md). This also explains why the comparison of rings and the comparison of marks use the **same** covers. Relabeling and determining the inverse require only propagation and restriction, polynomial even for the growing sheet sizes.

## The supplied class and a limitation of unmarked data

Use [the source audit](../planted-orbit/source.md), including its hypotheses on the archived compiler. The shifted $2q$-strand input gets its closing rotation and a $T(3,5)$ cap. Its adjacent plat has $q+2$ pairs and $`|\beta|+2q-1+30`$ letters for shifted word $`\beta`$. The supplied action is constant on the old part at a double transposition and active on the cap. Print its top tuple with any forced stabilization labels. Given **any** connected output five-sheet action, restrict the old top, recover the seam by propagation and read the cap product as in the audit. The two compositions fix the labeled actions and commute with relabeling. An alternative on either side therefore cannot turn into the supplied class on the other. With the diagram known, $7b$ bits specify a five-sheet top tuple. Equivalence is over the fixed base.

Under the cited compiler and longitude table, $`a_0,b_0`$ count nonconstant old classes with longitude trivial or equal to the meridian, respectively. There remain $`1+8a_0+b_0`$ connected classes. The additional comparison identifies the ring of the supplied cover with that of its counterpart and does the same for **each** alternative, including the maps involving other covers in the window. The correspondence does not require those rings to separate the classes.

Indeed, on the two-copy control $`T(3,5)\#T(3,5)`$ the supplied class and the other class have **isomorphic oriented rings for every coefficient in the guarantee**, even on the hyperbolic output. More generally, arrange $j\ge 2$ identical oriented local knots on a round circle in disjoint balls permuted by rotation through $`2\pi/j`$. Tying a copy of $T(3,5)$ in each ball this way presents the connected sum of $j$ copies. The two-copy drawing can use either orientation on a factor since complex conjugation of both coordinates in $`S^3\subset\mathbb C^2`$ preserves ambient orientation and reverses the standard torus knot. Rotation preserves orientation and the preferred slope, so extends over the filling. Take the basepoint on the axis, transporting basings by one path if necessary.

By the [checked fiber count](../check-fibers/review.md) there is a unique connected class with exactly a given one of the $j$ factors active. These $j$ classes are distinct over the identity. Rotation permutes them transitively, since conjugations from basings cannot change constancy of the restrictions. It induces a symmetry of the entire covering category with fibers, pullbacks and oriented rings. Conjugating this symmetry by our dictionary gives such a symmetry on the **unmarked data** of the output. For $j=2$ it exchanges the two classes. This does not identify the classes over the identity or assert a homeomorphism of the hyperbolic output implementing the exchange. A named longitude reading on the first factor distinguishes the two. This control is separate from any assumption about the compiler image.

See [the tests and source comparison](checks.md) for the even obstruction, a nonzero transfer at even degree, and verification limits.
