# Arbitrary new curves on the product host

**Order count, even without a length bound.** Take the product version of the triangular host with one separate meridian box per single and XOR, followed by the zero-linking replacement. Allow also the constant boxes of [fixed-markings](../fixed-markings/realization.md) at `724d6dc8157a18dbc7419ae2527d718059b5e66e`. Give all the two-port scores for free. On this fixed host, exact affine recovery of the sum of the third products needs $`\Omega(\log m)`$ further five-sheet order readings. This holds even for arbitrary new curves, including ones drawn **after** the final replacement. Long words attain $`O(\log m)`$ readings on the host with the separate boxes. Neither statement bounds the number of arbitrary **pairing** values. The short-path argument of this ticket covers such data with a different hypothesis.

## The first homology of a useful subfamily

Use [local-loops, Sections 2–3](../../../../../marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md) at `2e5b175566e938b4b69abae7ea8fb992f900951a`. This is the product and torus-knot cap source, **without** a uniqueness requirement. Use identical oriented gluings of all caps. Write $M$ for the common fiber meridian. Each cap has presentation and longitude

```math
a^3=b^5,\qquad M=a^{-1}b^2,\qquad l=a^3 M^{-15}.
```

The surface is planar. One can use the union of the cap presentations over the common $M$, with the single extra relation $`M(\prod l_i)^{15\epsilon}=1`$ for a fixed sign $`\epsilon=\pm1`$ and suitable cap order. Indeed the surface loops other than the last are the cap longitudes up to a common sign. They commute with $M$ already in each cap, and the last boundary is eliminated by the surface relation. Reversing the order absorbs inversion of the whole product. Replacing the tree ball by the simply connected routing piece leaves this presentation unchanged.

Use travel order for words. Label $`M=(12)(34)`$, $`Q=(12345)`$. Take $`b=Q^3`$ and $`a=M\circ Q=(245)`$ at an active cap, with ordinary function composition on permutations, so traversing $`a^{-1}b^2`$ gives $M$. At an inactive cap take $`a=b=M`$. Thus we pick **one** compatible transitive action per assignment. The padding cap makes the active count $r$ odd. This subfamily suffices for a lower bound required on every class.

Put $`k=(1-225\epsilon r)/2`$. For these actions the product source before extra boxes has upstairs first homology

```math
\mathbb Z^{2(r-1)}\oplus
(\mathbb Z/3)^r\oplus
(\mathbb Z/|k|)^2 .
```

Here and below a cyclic order is positive. The assertion concerns the five-sheet cover of the base. We compute in the lifted presentation complex since the fundamental group determines first homology.

**Cap calculation.** Denote by $`D_1,D_2`$ the cycles going twice around $M$ on its two transpositions, and by $`D_0`$ the cycle going once at its fixed point. Set $`D=D_1+D_2+D_0`$. Within an active cap contract four consecutive edges of the lifted five-cycle of $b$. Write $B$ for its total, and $`A_j`$ for the edge of $a$ starting at sheet $j$ after contraction. Eliminate the individual $M$ edges by their defining words. The only remaining equations are

```math
3A_1=3A_3=A_2+A_4+A_5=B .
```

Let $`\beta_j`$ be the chain for $`b^2`$ starting at $j$, so that $`\sum_j\beta_j=2B`$. Reading $`a^{-1}b^2`$ gives

```math
\begin{aligned}
D_1&=-A_1-A_5+\beta_1+\beta_5,\\[0pt]
D_2&=-A_3-A_2+\beta_3+\beta_2,\\[0pt]
D_0&=-A_4+\beta_4 .
\end{aligned}
```

Consequently $`D=B-A_1-A_3`$ and $`3D=B`$. The three cycles and $`v=A_1-D`$ give a presentation with only $`3v=0`$. For the inverse set $`B=3D`$, $`A_1=D+v`$, $`A_3=D-v`$, and solve the displayed equations for $`A_5,A_2,A_4`$ with unit coefficients. Their sum is $B$. Every lift of $`a^3`$ represents $`3D`$.

An inactive cap has three components. On the single sheet, $M$ generates and $l$ vanishes. On a paired orbit contract one $b$ edge and call the other $B$. With the contracted edge first the equations are $`2A_1+A_2=2B`$ and $`A_1+2A_2=3B`$. Thus for the cycle $`D'=2B-A_1-A_2`$ we have $`A_1=D',A_2=4D',B=3D'`$ and no remaining relation. Traversing $M$ contributes $`-D'`$ from the first sheet and $`2D'`$ from the second. Hence the two lifts of $`a^3`$ match the two chains of $`M^{15}`$ in these coordinates. Each lifted longitude vanishes.

**Glue and fill.** Glue the cap complexes along the common lifted meridian graph, which is three circles. The first active cap is connected. Each further active cap identifies the three independent cycles with the existing ones, adds its order-three generator and adds two free generators from the kernel on degree zero in Mayer–Vietoris. An inactive cap identifies its three cycles, adding nothing. The degree-zero kernels are free so the extensions split. These computations can equivalently be made with mapping cylinders for the meridian graphs.

For the final relation, within each active cap replace the lifted longitude chain by a loop of class $`3D`$ followed by the lifted path of $`M^{-15}`$. Negative longitude powers give the reversed paths and negated loop classes. The paths all lie on the common meridian graph, so the concatenation introduces no new degree-zero generator. The total from the loops is $`uD`$ with $`u=45\epsilon r`$, and the remaining meridian exponent is $`1-225\epsilon r=2k`$. Thus the five lifts impose just

```math
kD_1+uD=kD_2+uD=2kD_0+uD=0 .
```

Twice each of the first two relations plus the third gives $`(2k+5u)D=D=0`$. Eliminate $`D_0`$ and the answer follows. [Meridian.lean](Meridian.lean) verifies the equivalence of the relations. [caps.py](caps.py) contracts a tree and computes integer invariant factors from the full five-sheet presentations, checking $62$ choices through five caps with both signs.

For a surgical installation the [separate boxes](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/surgery.md) at `dca2972a89645dfc14b18f533c58d8437367e1e0` add only factors of order $121$ at slope parameter $30$. Optional parameter $240$ adds order $961$. Drawing more test curves has no effect. The [zero-linking replacement](../../../../../marked-covers/runs/marked-covers-dec29/tickets/lifted-linking/transfer.md) at `21c26e61f65d1b2c364d557607267a3864726192` preserves upstairs integral homology under its candidate hypotheses, for any tree in that argument. The exponent bound therefore applies even to marked curves with unknown images under the collapse.

## A large set of assignments with very few possible orders

Use the mixed host with $m$ a multiple of four, $`n=11m/2`$, and bits first. Let $`h=m/2`$. Take no matching edges. For each $`1\le i\le h`$ set bit $i$ to $`x_i`$, bit $`h+i`$ to $`1-x_i`$. Its third port chooses $i$ or $`h+i`$, with $`y_i`$ indicating the first choice. A distinct center makes the opposite choice. All other ports use constant exits different from their own bits. There remain $m$ centers available for constant padding. All $`2h`$ variables are independent. The aggregate is $`T=\sum_{i=1}^h x_i y_i`$ and every two-port coordinate is affine in the variables. Prefix products within a matching row are indicators of intersections of partner sets, and within a bit row consecutive products are just the bit.

Count active singleton caps before the parity cap. The bit rows contribute $`h(n-1)`$. Each of the $`9m/2`$ other rows choosing index $t$ contributes $`1+n-t`$ from its directed bit and prefixes. Each pair of opposite choices has constant total. The remaining $m$ centers allow all consecutive totals in an interval of width $`m(m-1)`$, with endpoints of order $`m^2`$ independent of $x,y$. In particular all odd totals in the interval occur with the parity cap inactive.

As $r$ runs over these odd totals, $`|k|`$ runs over a progression of step $225$, residue $112$ or $113$ modulo $225$. Both residues are coprime to $225$. The interval length is a fixed positive fraction of the upper endpoint for all sufficiently large $m$. The prime number theorem for fixed arithmetic progressions, for instance [Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5), gives a prime in that progression inside this interval for every sufficiently large $m$. Indeed the main-term increment is of order $`m^2`$, with errors $`O(m^2/\log m)`$. Choose those constant center exits once for the test. This choice is only a restriction used in the lower bound.

The torsion exponent then divides $`3\cdot |k|\cdot121\cdot961`$, which has at most $36$ divisors. Include infinite order as one more symbol. Even allowing an ordering of all lift components, their orbit lengths and an arbitrary rule for reporting these orders, each new curve gives a constant-size alphabet, for example at most $`(1+5\cdot37)^5`$ transcripts. Indeed a lift component traverses the downstairs curve once per sheet in its permutation orbit. Its class lies in the same upstairs group. This does not depend on the combinatorial length, the choice of new base paths or a locality assumption.

For **any** affine price $L$ of the two-port data, $`T-L`$ takes at least $`h+1`$ distinct values, separated by at least $`1/2`$ along some increasing chain. Each two-bit summand $`xy-\alpha x-\beta y`$ has alternating difference one, hence range at least $`1/2`$. Start at all minima and switch each pair to its maximum in turn. Thus the extra transcript needs at least $`h+1`$ values even with arbitrary decoding of that transcript added to $L$, and even at uniform error strictly below $`1/4`$. This forces logarithmically many order readings. If all the old bits can enter a nonlinear decoder for free the conclusion fails. The same proof applies to a decision tree on new order readings alone, at its worst depth.

## Long curves can realize the logarithmic count

This is a geometric countertest for **supplied configurations**. Use the fixed product source with the separate boxes, with the old graph preserved. All based access walks and their repetitions count toward length. There is no optimization over assignments.

Represent a known Boolean input by a path with permutation $1$ or $M$ in the common frame. Concatenation gives XOR. We give a constant word for a conjunction, using one chosen cap's generator $a$. For inputs $X,Y$ and conjugation $`C_s(t)=sts^{-1}`$ in travel order define

```math
b'=C_a(Y),\qquad d=Xb'Xb',\qquad e=C_a(d),\qquad
G_a(X,Y)=e M e M e .
```

At an inactive cap the word gives identity. At an active cap it gives $M$ exactly for two true inputs and identity otherwise. This is a finite identity. [digits.py](digits.py) enumerates the $`120^2`$ possible pairs for fixed $`M=(12)(34)`$, keeps exactly the nine solutions of the two peripheral equations and checks all four inputs on each. All other choices of $M$ follow by simultaneous conjugation. The check uses ordinary action words, no reading of a cap choice by the constructor.

For each cap including the padding cap start by forming the $m$ third conjunctions with this same gate. Add the supplied bits in binary using XOR and conjunction, separately for each cap. Here is a polynomial length bound. Group rows of binary digits in threes. At each position replace $`u,v,w`$ by the sum bit $`u\oplus v\oplus w`$ and the carry $`uv\oplus((u\oplus v)w)`$ in the next column. This takes constant depth per layer. Keep at most two extra rows ungrouped at any layer, so in $`O(\log m)`$ layers two rows remain, of width $`O(\log m)`$. Ripple the final carries in that same depth bound. All fan-ins and word expansions per gate are bounded. Unfolding each output separately therefore gives polynomial length, even charging polynomial-length access paths for the generators. Inactive caps give all-zero outputs. Concatenate corresponding digit words over **all** caps. Odd parity of the active count gives exactly $`M^{d_j}`$ for the desired digit $`d_j`$. This works on the full assignment space for the sum of the prescribed directed products.

To read by orders, let $V$ be the concatenation, in the same frame, of the separate positive meridians for the two directed inputs of every third pair. Their permutations are trivial. On a moved sheet their classes are independent generators of order $121$ when active and zero otherwise. On the paired sheet they are opposite. If any output digit is one, some input is active. For digit word $W$ use the closed word

```math
(V W V^{-1} W^{-1})^{61}.
```

The lifted $W$ paths cancel. Its class is the digit times the class of $V$ since $`122\equiv1\pmod{121}`$. The maximum order is exactly $`1+120d_j`$ including when every input vanishes. Hence $`\lceil\log_2(m+1)\rceil`$ long curves suffice. The affine recovery uses the binary place values and constant divisor $120$, with weights of $`O(\log m)`$ bits or shared doubling. The total incidence can be large.

For clarity on the geometry, the cap loops, fiber and accesses can be taken in the pre-box graph and retained by the box and final replacements, using the sphere and local accesses of [the first construction](../lift-invariance/geometry.md) at `e1b104c1b15018cc140d137882fe678b277cfa63`. Alternatively push the based graph paths off the drilled tubes first. The common frame on the central product identifies $M$ and active control meridians with the stated opposite-sheet convention. Each finite list of word paths in the resulting **fixed** manifold admits pairwise disjoint simple polygonal representatives by taking parallel passages and separating joins in three-dimensional balls. Use the homotopies to reindex lifts. This may require subdivisions. With polynomially many path occurrences one can put a distinct port at each end in the tubes, join by generic broken segments in vertex balls, and use a plane arrangement through the resulting segments in each simplex and compatible subdivisions of the faces. The number of segments and planes is polynomial, and in dimension three the number of cells is polynomial. Alternatively the paths can be supplied simply as walks on the original mesh. No bound by a constant on visits, vertex load or length of the new markings in the original mesh is being used for this upper bound. It does not change the filling or the family of covers.
