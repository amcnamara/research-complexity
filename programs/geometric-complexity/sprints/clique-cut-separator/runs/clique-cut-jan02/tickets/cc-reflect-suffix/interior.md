# Almost all digits can be free, even away from ties

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** For the [registered problem](../../../../MODEL.md#the-registered-test) the following easier-looking test has exactly the same polynomial and quasipolynomial growth questions. It suffices to charge **one** list only at interior genuine rows against strictly positive forbidden arrays, only on pairs far apart in both Hamming and integer distance. Even there allow a prescribed number of arbitrary errors and a small additive error elsewhere.

This is a statement about the separator and the shifted nonnegative widths. The original zero, all cancellations, cut signs, free gap and every old word loss are recovered exactly. A known offset in a larger word reading is subtracted before recovering the old losses. If raw larger cut readings must themselves still be tied, use [the two-pin result](copies.md) with the smaller error allowance.

## Restricted test

Write $L$ for either $`D(W+1)`$ packed bits on decoded arrays or $`2DW`$ raw bits on physical names, with $`D=\binom{3R}2`$ and $W$ the registered field width at clique size $R$. Write $`a(x)`$ for the corresponding integer position from [the window comparison](window.md#statement). In either order take any fixed $`0\lt\delta\lt7/9`$ and $`\nu\gt0`$. Set

```math
 \tau=2^{-L^\nu},\qquad t=\lceil L^{2/9+\delta}\rceil,\qquad
 \beta=L^{-\delta/4}.
```

All conditions below apply simultaneously.

1. Require both sides to have strictly positive entries. After normalization to unit mass require each entry to be at least $`\tau`$. Require every word reading that is not identically zero as a linear functional to have absolute value at least $`\tau`$. Keep genuine rows and forbidden columns only. Require also that the entire closed coordinate cube of radius $`\tau`$ about the normalized row lie in the genuine cone, without fixing its mass inside the cube.
2. Require $`|a(x)-a(y)|\ge 2^{L-t}`$. On every interval of at least $t$ consecutive positions the fraction of differences must be between $`1/2-\beta`$ and $`1/2+\beta`$. Test this on **both** the ordinary binary expansions of the positions and their fold digits, meaning the raw inputs for the original reflection and the complemented Gray digits for the packing. All lengths include leading zeros.
3. For one arbitrary $`0\lt\epsilon\le1`$ allow $u$ common nonnegative products to approximate $`(a(x)-a(y))^2-\epsilon`$ to absolute error at most $`\epsilon/(2(u+3))`$ on these entries. Allow up to

```math
 S_0=2^{2L-L^{2/9+\delta}}                                        \qquad (14)
```

additional entries there to have arbitrary error. In particular the products can be redesigned after the exceptions are chosen, or the exceptions after seeing the products. This is an absolute count, so a fraction $`2^{-L^{2/9+\delta}}`$ of the observed entries is also allowed.

**Conclusion.** A polynomial budget on these tests for all sufficiently large sizes exists if and only if $`p(n)`$ is polynomial. The same equivalence holds for quasipolynomial budgets. This applies separately to each order, including any specified physical bit order and any edge order. The reverse implication uses exact full factorizations at admissible shifts from [the earlier comparison (8)](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md). The forward implication works at every positive shift meeting the error test. In particular no scale is fixed by the reduction. All prices are nonuniform and real.

The power $`2/9`$ cannot be decreased for this **absolute count in the ambient length**. Every genuine array has all coordinates nonnegative. In the packed representation that fixes $D$ leading digits. In the raw representation each pair of fields satisfies the order constraint on a fraction $`(1+2^{-W})/2`$ of the choices. There are thus at most $`2^{2L-D+o(1)}`$ promised entries in either convention. Here $`D=\Theta(L^{2/9})`$. With any power strictly below $`2/9`$ one could erase the entire promise. No sharp statement about the boundary constants, fractions of the promise or the value of the full width follows.

## Keep many digits independent

Use [the padded signed map](window.md#making-the-tagged-copies-on-signed-inputs) at clique sizes $`r,R`$ with $`R\ge3r`$. Denote it by $F$ with dilation $A$, old edge count $d$, old unsigned width $w$ and padded output width $`w_*`$. Place the padded unsigned fields at the top of the large fields. Set

```math
 \ell=W-w_*,\qquad b=\lceil\log_2(32d!\,R^2D^2)\rceil,\qquad
 q=\ell-b,\qquad T=2^q .
```

Take the regime $`q\gt0`$ as ensured below. For every edge independently, put $`2DT+z^+`$ and $`z^-`$ in the low bands of the positive and negative fields, for arbitrary integers $`0\le z^\pm\lt T`$. In packing set $`z^-=0`$. Thus the whole signed image is

```math
 Z=2^\ell F(Y)+Q,\qquad Q_e=2DT+z_e^+-z_e^- .
```

There is no carry since $`0\lt Q_e\lt3DT`$ and the unsigned low fields are below $`2^\ell`$. Each choice of the low bands gives a copy. Raw names recover each low field directly and distinct old names are retained in the high bands. In packing the low residues determine the choices, and the remaining signed array determines $Y$ on the old pairs. Take one old representative per array in this order and extend back to all names. Thus the copies are disjoint on each side and

```math
 \log_2 K_{\rm raw}=2Dq,\qquad \log_2 K_{\rm packed}=Dq .
```

**Interior.** The entire closed cube about $Q$ of radius $T$ lies in the $R$-clique cone. To check this, for edge $e$ use the [axis perturbation](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/slots.md#a-genuine-interval-and-a-forbidden-interval-on-each-axis). With $`k=3R`$ and $`B=\binom{k-2}{R-2}`$, assign each mask meeting $e$ in $j$ labels the signed coefficient $`a_j/B`$, where

```math
 a_2=1,\qquad a_1=-\frac{R-2}{k-R},\qquad
 a_0=\frac{(R-1)(R-2)}{(k-R)(k-R-1)} .
```

These draw the single edge $e$ with weight one and all other edges zero, by counting the possible completions at incident and disjoint edges. Each $`|a_j|\le1`$. The constant edge array $`2DT`$ has weight $`2DT/B`$ on every mask. A point of the proposed cube differs from this array by at most $`2T`$ in each of $D$ coordinates. Summing the signed corrections therefore leaves every mask weight nonnegative.

## All signs and the free region

For an old genuine input $`F(Y)`$ is genuine, so adding $Q$ puts the radius $T$ cube about the image inside the cone. For a negative old entry the corresponding old pair is still negative at the image. The old separator will reject all such strings separately by $d$ inequalities, so the products need only be used at **nonnegative** old arrays. All such images have every entry at least $T$.

Let $U$ denote any one of the four homogeneous word readings on the large grid, using the [reviewed formula](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#scope). On $`F(Y)`$ all of them are integers. Its pairs, mass and unnormalized singleton totals are integers by the choice of $A$. On a unit mask every reading lies in $`[0,R^2]`$. For any nonzero functional $U$ we have

```math
 \frac{T}{R(R-1)}\ \le\ U(Q)\ \le\ R^2 m(Q)
     \ \le\ 3R^2D^2T\ \le\ 2^\ell/4 .
```

For the lower bound use the radius $T$ cube and move opposite the sign of a nonzero coefficient, of absolute value at least $`1/(R(R-1))`$. For the upper bound sum over genuine masks. This preserves the sign of every strictly negative reading of $`F(Y)`$ and makes every nonnegative one strictly positive, excluding identically zero functionals. All large nontrivial readings thus have absolute value at least $`T/(R(R-1))`$. In particular an old safe point stays safe and a cut violation is still strictly forbidden by the designated test. On nonnegative inputs $`m(Z)\le D2^W`$. The normalized entries, the absolute nonzero readings and the genuine radius all meet the common lower bound

```math
 \frac{T}{D R^2 2^W}=\frac{2^{-w_*-b}}{DR^2} .                  \qquad (15)
```

**Cone reflection even at a free corner.** For any old array outside the genuine cone there exists a valid integral facet normal $f$ with $`\|f\|_1\le d!`$ and $`f(Y)\le -1`$. This is the [cofactor bound in the grid review](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md). The old clique vectors span, and signed minors of $`d-1`$ independent tight generators suffice. Extend $f$ to a pair reading $G$ on the large grid. On a mask with $j$ old labels use $f$ on its old pairs plus $`d!(j-r)^2`$. The squared term is a homogeneous linear form by the mass and singleton identities. If $`j=r`$ the first term is nonnegative. Otherwise the penalty covers its possible loss of $`d!`$. Hence $G$ is nonnegative on the large cone and on a unit mask is at most $`d!(1+R^2)`$. The penalty vanishes on the entire padded subspace by the old span argument. Therefore

```math
 G(Z)=2^\ell A f(Y)+G(Q)
 \le -2^\ell A+3d!(1+R^2)D^2T\lt0 .
```

Together these facts preserve the free region in both directions on the image. No such facet list is installed in a proposed separator.

**Restoring every word.** Use the designated large cut $`U_x`$ for old word $x$ with $`1+s-v`$ pads for controls $`s,v`$. Write $`A_x`$ for the old homogeneous loss. Exactly

```math
 A_x(Y)=\frac{U_x(Z)-U_x(Q)}{2^\ell A}.
```

The background in this equation is fixed throughout a copy. Thus even every old zero loss can be read back exactly, including those on all names of zero. The designated large reading alone is generally positive there. No direct transfer of a competing body's support across that offset is asserted. We first recover the exact old cube lift. Only then use the [checked grid implication](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) for all original normalized mixtures with their common winner, ties and strict losers. The desired width is still for a single shared dictionary, with the polynomial overhead of that implication.


## Count the untested pairs

Drop the old negative columns in the copies and keep all other old required and forbidden names as above. Choose a fixed integer $m$ so large that

```math
 7/m\lt\min(9\nu,9\delta/2).
```

Use $`R=r^m`$ for every sufficiently large $r$. We have $`W=\Theta(R^7)`$, $`L=\Theta(R^9)`$ and $`w_*+b=O(r^7+\log R)`$. Thus $`q\gt0`$ and (15) dominates $`\tau`$. Every copied row and column meets the first condition, and

```math
 L-\log_2 K=O(D(w_*+b+1))=o(L^{2/9+\delta/2}) .
```

Count failures of the second condition even over **all** length $L$ words. The normalized folded integer is a bijection, as is the Gray conversion. There are at most $`2^{2L+1-t}`$ ordered pairs too close in position. For a fixed interval of length $`j\ge t`$ and either digit system, the number of differences between two independent uniform words is a sum of $j$ independent fair bits. The probability of a deviation beyond $`\beta j`$ from half is at most $`2\exp(-2\beta^2 j)`$. Indeed the exponential moment of a centered bit at $`\lambda`$ is $`\cosh(\lambda/2)\le\exp(\lambda^2/8)`$ by the series. Use $`\lambda=4\beta`$ on each tail. A union bound gives at most

```math
 S\le S_0+2^{2L}\left(2^{1-t}+4L^2\exp(-2\beta^2 t)\right)
    \le 2^{2L-\Omega(L^{2/9+\delta/2})}
```

exceptional entries on all the copies, including missing and inaccurate comparisons. If any word is absent from the original partial table, give its factors arbitrary nonnegative values. Disjointness of the chosen representatives lets us count each exception just once. As $`\log(u+3)`$ is polylogarithmic for either budget, we have $`(u+3)(K+2S)\lt K^2`$ eventually. Apply [the independent set argument](copies.md#from-entries-to-copies) and [the strip correction](window.md#a-missing-strip-forced-by-the-other-copies).

One full copy has exact width $`v\le3u+6`$ at half the shift, or $`v\le u`$ at the original shift if the tests are exact outside the exception set. For the latter assertion count all inaccurate entries as exceptions before taking the independent set. Then [the return to old bits](window.md#price-of-the-return) and the extra $d$ old sign constraints give

```math
 p_r\le v+4N_r+d\quad\text{in packing},\qquad
 p_r\le v+6N_R+O(N_r)+d\quad\text{in the original fold}.
```

The affine offset in the packed scalar cancels between the two locations inside the recovered copy. In the original strings all new low bits are constants for this copy. The bounds count one shared lift with equations free. The choice of $R$ is polynomial in $r$ for every fixed pair of exponents, so both growth implications follow. The comparison does not price the generation of a real list, and it uses no search guarantee for finding a successful copy.

## What the test removes

The old corner labels and the observation schedule matter. For instance the estimates permit ignoring all required rows with exact ties of any nontrivial cut and every comparison between numerical neighbors. But there is no freedom to replace the list separately for each large interval, or to give a large additive error wherever the square itself is large. Even a tiny relative error compared with the square could remove the entire decrease. To prove a polynomial upper bound by this route it suffices to pay once, to the stated **absolute** tolerance, on the retained interior comparisons. A single hard example inside the deleted region gives no obstruction to such a list.

## Checks and scope

The [registered review](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) bounds the old facet coefficients. The [previous axial calculation](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/slots.md) varies one coordinate. The [concurrent canonical construction](https://github.com/amcnamara/research-complexity/blob/d0926c5c4ef42eeb1013500c97093287f53984a5/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-canonical.md) preserves designated tight readings on a different slice. The deduction here uses an entire cube of independent low digits and counts arbitrary missing comparisons after changing scale in the grid. It requires no claim about shorter marginals, uniform lifts or literature priority.

[Kol, Moran, Shpilka and Yehudayoff, Theorem 5](https://www.cs.tau.ac.il/~shpilka/publications/KMSY2-14.pdf#page=5) compares approximate nonnegative rank and the smooth rectangle bound for Boolean matrices. Here the target has real entries, the tolerance depends on the proposed width and the shift, and an arbitrary set of exceptions need not have any rectangular structure. I checked the linked version, searched the local and program indexes for interior radii and robustness and used the public semantic and offline academic indexes for additive nonnegative approximation with the [earlier coverage limits](window.md#attribution-and-checks). The DOI `10.1007/s00037-018-0176-4` yielded seven indexed citations and no indexed references. I did not check all editions.

[Interior.lean](Interior.lean) verifies the axial cancellations, signed margin and tie correction, validity of the extended facet on a large mask and strict failure after adding the background under the stated bounds. All four declarations report only `propext`, `Classical.choice` and `Quot.sound` at Lean 4.19.0 trust zero. [interior.py](interior.py) uses [window.py](window.py) and the [opening block controls](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/clique-cut-separator/controls.py). It checks 207 axial readings, 1,320 lifted word comparisons and 342 exact tie recoveries. The old block counts $`3/2,2,5/2`$ exercise violation, tie and the free region, with separate zero and signed checks. These are local tests with shortened fields. The full embeddings, rank correction, counts and all asymptotics are hand arguments. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/interior.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Interior.lean")
```
