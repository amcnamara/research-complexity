# The cost of prescribing the optional faces

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author adverse.** The [complete cut](carriers.md) minimizes over an upward class of physical faces. There is a reason to keep this minimum. Near a single actual mixture we can make a whole facet of optional vertices. Even if **every other physical face** has its membership fixed and **every nonzero word slice** is unchanged, prescribing just those vertices can cost exponentially much in the pair dimension. Either uniform answer on the facet costs at most linear overhead. This is an obstruction to using a hard completion as a witness against an unrestricted lift.

## 1. Statement

Use [the direct model](incidence.md#1-which-supports-are-charged), $`r\ge4`$, $`d=\binom{3r}2`$ and $`l=d-1`$. Let $P$ be any admissible full-dimensional outer with a lift of size $p$ and indicator cost $h$. For $`A\subseteq\{0,1\}^l`$ let $`\sigma(A)`$ be the minimum lift size of a polytope in the unit cube with Boolean points exactly $A$. Use zero for the empty case.

There is a common summand of $`3l`$ segments giving a refined outer $`P'`$ with a lift of size $`p'=p+6l`$ and a facet $F$ affinely identified with the unit cube. The corner vertices $`v_a`$ are neither required winners nor on marked facets. In particular they are optional. For **each** $A$ there is an allowed upward class $`\mathcal H_A`$ for $`P'`$ containing precisely those singleton corners indexed by $A$, identical on all other faces, with

```math
             \sigma(A)\le\Phi_{P'}(\mathcal H_A)
                         \le \sigma(A)+h+O(p).                       \qquad (1)
```

On any fixed outer lift the complete cuts at **all nonzero** $`b\in\mathrm{conv}\{a_x\}`$ in [carriers, (3)](carriers.md#1-the-face-class) agree for all $A$.

There is also a partial indicator test on $`P'`$. Keep the full original requirements of the question on this body. Include one indicator per prescribed positive corner and, at each prescribed negative corner, forbid the zero face of the support of **any** certificate for a strict exposing direction of the corner. These additional exclusions are imposed for this comparison only. Denote the new price by $`h'(A)`$. For any choices on a lift of size $`p'`$,

```math
              \sigma(A)-p'\le h'(A)\le \sigma(A)+h+O(p).             \qquad (2)
```

For the displayed product lift the lower bound improves to $`h'(A)\ge\sigma(A)`$, still with arbitrary choices. Almost all $A$ have $`\sigma(A)\ge c\,2^{l/3}`$ for an absolute $`c\gt0`$. Yet the ordinary indicator test on $`P'`$ costs at most $`h+O(p)`$. In particular, a counting-order counterexample to the requested lower bound would remain one after refinement. The existence of such a counterexample is open.

## 2. An entire optional facet near a true price

Fix labels $i,j$. Use the uniform average $`u_*`$ of masks for which presence of $i$ implies presence of $j$. Thus $`p_i(u_*)=u_{*,ij}`$, on the boundary of the inequality $`p_i(w)\ge w_{ij}`$ valid on the mixture cone $W$. Every nonzero direct slope has **strictly positive** pairing with $`u_*`$.

Indeed in equal modes a pair of selected labels can occur together. In mode $10$ any single selected label can occur. In mode $01$ with at most two selected labels there is a mask avoiding both the selection and $i$. With at least three one can include three selected labels and also $j$ if needed. All these masks can be filled under the implication because $`r\ge4`$ and there are $`3r`$ labels. The remaining equal-mode or mode $10$ cases have identically zero slope.

Perturb $`u_*`$ slightly toward the unit vector of pair $ij$, then normalize to mass one. The unit vector violates the inequality since its singleton at $i$ is $`1/(r-1)`$. In the resulting open region outside $W$, still strictly positive on all nonzero slopes, choose a mass-one $u$ exposing a unique vertex $z$ of $P$. This can be done arbitrarily close to $`u_*`$ by avoiding finitely many tie hyperplanes.

Use linear coordinates $`m,L_1,\ldots,L_l`$ on normal space with $`L_a(u)=0`$ throughout, $m$ being mass. Identify forms with their coefficient vectors. Take the sum $H$ of segments from zero for the following three forms per axis,

```math
                      L_a,\qquad L_a+\delta m,\qquad L_a-\delta m.
```

For sufficiently small $`\delta\gt0`$ the entire closed box $`m(w)=1`$, $`|L_a(w)|\le\delta`$ stays in the same region of strict positive pairings, strict violation and strict wins of $z$. Set $`P'=P+H`$. At $u$ the exposed face is a translate of $`\sum_a[0,L_a]`$, an affine cube of dimension $l$. For any corner of this facet, its displayed summand endpoints have to maximize at **every** supporting direction there. Thus the last two forms force $`|L_a(w)|\le\delta m(w)`$ throughout its normal cone. A nonzero such direction has positive mass and normalizes into the box. This proves all corner assertions and the claimed proximity for the *entire* normal cones.

## 3. Changing only the corners

By [the reverse indicator coupling](carriers.md#4-the-original-indicator-price-and-one-strictly-positive-subtraction), take $`Q\subseteq P`$ containing all required vertices and avoiding the marks, of cost at most $`h+p`$. Thus $Q$ agrees on $W$, and for one positive scale all word translations fit in $P$. Both properties persist for $`Q+H\subseteq P'`$. This gives admissibility and the ordinary indicator upper bound, with every open winner included by strict exposure at some mixture. As usual a common dilation gives every joint column at every mixture, including losses and ties.

The cube $F$ misses all marked facets because its vertices do. Take

```math
               Y_1=\mathrm{conv}((Q+H)\cup F),\qquad
               Y=(P'+Y_1)/2 .
```

Both inclusions in $`P'`$ avoid all marks. The cost is $`h+O(p)`$ by the two-branch convex hull lift, summation and $`p\ge d`$. Homogenizing any unbounded lift at zero weight contributes only projected recession directions, which vanish. The two inner bodies touch the same faces of $`P'`$. Moreover for each touched face $K$ the second body contains a relative-interior point of $K$, by taking a midpoint with any such point in $K$.

Extend the affine cube coordinates $`t_a`$ to the ambient space. For $M$ sufficiently large the concave function

```math
        \psi(x)=M(h_{P'}(u)-u^\top x)+
                           \sum_a\min(t_a(x),1-t_a(x))
```

is positive on every vertex off $F$ and zero on every corner. It is then positive at every point off $F$ by concavity and on every noncorner of $F$ by the formula there. Intersect $Y$ with $`\psi\ge\epsilon`$ for sufficiently small $`\epsilon\gt0`$. This uses $`2l+1`$ further inequalities by taking auxiliary lower estimates of the minima. The resulting $`Y_0`$ still touches **every** previously touched face other than the individual corners. Indeed the finitely many relative-interior witnesses for those faces have strictly positive values. No required vertex is lost.

Let $`\mathcal H_A`$ add just the requested singleton corners to the class touched by $`Y_0`$. For nonempty $A$, adjoin by convex hull the affine image on $F$ of a separating polytope for $A$ inside the cube. Any face thereby met was already met by $Y$ since $`F\subseteq Y`$. Only the chosen singleton faces can be new, by extremality. For empty $A$ take $`Y_0`$ itself. This proves the upper bound in (1). Conversely, restricting any realization to $F$ by a single equation gives a separating polytope in the cube. This proves the lower bound. The only changed carriers are singleton corners. For a nonzero slope combination $b$ their normal $u$ has $`u^\top b\gt0`$, excluding them on that slice regardless of their membership.

For (2), the complete cut given by [carriers, (4)](carriers.md#1-the-face-class) includes all positives. Zeroing the support of a strict exposing certificate on the outer lift leaves exactly the preimage of the corresponding vertex. The complementary set of bits therefore has negative answer at a forbidden corner, and upward closure excludes the whole forbidden zero face. Conversely couple any admissible indicator for this partial test by [carriers, (7)](carriers.md#3-from-the-cut-to-a-physical-body), adding $`p'`$ inequalities. This preserves the prescribed positive corners using their chosen preimages. A point over any forbidden corner has every slack on the exposing certificate zero, impossible by the coupling. Restrict again to $F$. This uses no precision assumption and proves (2).

For the product lift, impose equations directly on the indicator polytope. Require zeros at all old coordinates identically zero over $z$. Fix the side segment bits at their endpoint values on $F$, and require each central segment's lower and upper slack bits to sum to one. Project onto the $l$ central lower bits. All prescribed positives persist for arbitrary chosen preimages. Indeed any preimage of a corner has old image $z$ and the same segment endpoints, by exposure at $u$ and independence of the central segments. At a negative Boolean point every coordinate in the chosen exposing support must vanish on this slice. For the old bits this follows since *all* preimages of $z$ can occur there, and for the segment bits by the forced endpoints. This contradicts exclusion of its zero face. Hence this projection separates without any additional inequalities.

## 4. How many choices can be cheap

Compare [Hrubeš and Talebanfard, Theorem 2.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=3) on Boolean separation. Intersecting their separator with the cube costs at most $`2l`$ additional inequalities. Here is a direct sign count with free equations and arbitrary fibers. The only external input to the count is the three-sign bound [there, Theorem 5.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=7).

With at most $q$ inequalities write the lift in slack coordinates $`s\in\mathbb R_+^q`$, padding if needed. Its affine equations are $`Bs=c`$ with at most $q$ rows, and its affine image is $`Ts+v`$ in the cube. This follows by taking the slack image before imposing nonnegativity. Lineality with zero slack has zero physical image by boundedness. Pad the equations with zeros. At any Boolean point $a$ membership is determined by the signs of the minors of

```math
              \begin{pmatrix}B&c\\[0pt] T&a-v\end{pmatrix}.
```

In fact the last column must be in the cone generated by the others. A minimal nonnegative representation uses independent columns by perturbing along a dependence. Span, independence and coefficient signs on any independent sublist are determined by ranks and determinant ratios. This includes zero as the empty combination.

Across all $`2^l`$ choices these are at most $`2^{O(q+l)}`$ polynomials of degree at most $`q+1`$ in $`O((q+l)^2)`$ real parameters. Pad by constants if the sign bound needs more polynomials. Thus at most $`2^{O((q+l)^3)}`$ different sets have such witnesses. For $`q=\lfloor c\,2^{l/3}\rfloor`$ with a small enough positive absolute $c$ and $l$ sufficiently large the fraction is at most $`2^{-2^{l-1}}`$. These are counting estimates for the optional choices only.

For an unconditional comparison start with the intersection of $`[-1,1]^d`$ and $`w_A^\top x\le0`$ for every pure mask. It is full dimensional, with zero supplying every mixture support and the only open winner by spanning. The only facets through zero have nonnegative pairings on every word. The singleton inner body at zero suffices. After refinement the ordinary cost is at most $`2^{O(r)}`$, while (1) and (2) give $`2^{\Omega(r^2)}`$ for almost every prescription. This displayed initial description is above the budget in the question. The preservation implication at counting order is conditional on an input at that order.

**What survives.** All tests required by the question leave these choices free. The estimates do not decide the cheapest class, or show that the two extreme classes on *all* optional faces are cheap. The only normals outside the true mixture cone used here are geometric witnesses for absence of contact. The [same scope and comparison pin](incidence.md#scope-and-comparison) apply. No priority or independent verdict is claimed.
