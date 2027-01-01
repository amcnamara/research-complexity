# Exponential standalone cost and a polynomial refit on the same strict losers

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Fixed reversed-slot SWITCH body $H$, $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. I use only the [direct mixture family](../../../../MODEL.md), the [price and transfer checks](payment.md#1-price-and-controls) and the [facet and column comparison](columns.md) at `103dccbfde878d11cb98f50c79640c45a4ee315e`. Assume the supplied homogeneous comparison premise **including the retained first-round digits** as detailed below.

**Result.** There are simultaneous families of boundary-only and strictly losing vertices of this very $H$ near **every** mode $01$ facet of sizes 2 through $2r$. On their union, together with every full winner, one polynomial-width refit pays every word on the entire simplex with the actual offsets after a single dilation. Even on the selected **strict losers alone**, every choice of linear charges nonnegative on actual rows that leaves all remaining payments to translation inside $H$ has nonnegative rank at least $`(3/2)^{r-2}`$ for all sufficiently large $r$. The refit therefore evades this whole class of separate repairs. The union here need not include every vertex.

## 1. Geometry of the first comparison signals

Let $`L=r(r-1)`$, $`G_x(w)=a_x^\top w`$, $`T_z(w)=h_H(w)-w^\top z`$, using the notation and [sign refinement](payment.md#2-one-orientation-per-word-on-each-normal-cone) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23`. Write $`N_z`$ for a vertex normal cone. All $y$ in cone arguments below are geometric dual tests. In particular the signed contrasts of actual rows below never become price rows.

Use the unsimplified zero-function intermediate signals of [Black et al., Hexagon v1, (3), p. 9](https://hexagonmath.org/pdf/2612.00451v1#page=9), [Lemma 6.2, p. 16](https://hexagonmath.org/pdf/2612.00451v1#page=16), [Section 7.2 and (27)](https://hexagonmath.org/pdf/2612.00451v1#page=18) and [Lemmas 8.1 and 8.3](https://hexagonmath.org/pdf/2612.00451v1#page=19). The [regional review](../om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c` used only part of this information. Here we additionally use the actual first-round digit property of the supplied graph. This is an external preprint premise.

For $`s=\|y\|_\infty\gt0`$ and pair coordinate $e$, the recorded bits are between zero and $s$. Within one copy they are the bits of

```math
          K+\lfloor K y_e/s+\theta\rfloor
```

scaled by $s$ whenever the fractional part of $`K y_e/s+\theta`$ is at least $`1/\rho`$. Here $`K=2^b\gt(4N)^d\gt d^{2d}`$ by (3) of the preprint with $`N=8(2dU_0)+1`$. Each copy has $`0\lt\theta\lt1`$, $`\rho\theta=2`$. At every point at least one copy is genuine on all first-round coordinates. The first norm and every represented bit are linear on each $`N_z`$ by retention of every comparison in the [SWITCH lift](../om-switch-local/checks.md#what-the-external-input-supplies).

**Diameter.** Any two nonnegative members of $`N_z`$ normalized to maximum coordinate one differ by at most $`2/K`$ in each coordinate. On their segment the norm is identically one by linearity. A larger coordinate range would contain two distinct integer multiples of $`1/K`$ in its interior. At both such points the digit guarantee holds for that coordinate in one fixed copy since $`\theta\ge1/\rho`$. The two words differ in at least one bit. An affine signal bounded between zero and one that takes an endpoint value at an interior point is constant on the segment, a contradiction.

## 2. The vertices covered

For $`V\subseteq[k]`$, $`2\le|V|\le2r`$, let $a$ be the slope of the mode $01$ loss $`g(|A\cap V|)`$. The [tight masks](columns.md#every-nonzero-profile-in-the-list-is-a-facet) have pair vectors spanning $`a^\perp`$. Take **any** basis of $d-1$ such mask vectors and let $b_0$ be their mean. Choose any label $p$ in $V$. Let $o$ be the mean over masks consisting of $p$ and $r-1$ labels uniformly from outside $V$. Take any disjoint mask $D$ of size $r$ and set

```math
 w_*=(99o+b_0)/100,\qquad
 \epsilon=d^{-\lfloor3d/2\rfloor},\qquad
 y_t=(1+t)w_*-t w_D,\qquad 0\lt t\le\epsilon .                         \qquad (1)
```

Let $`Z_*`$ contain every vertex whose cone contains any such $`y_t`$, over **all** these choices. Also include all vertices winning on full mixture regions. We use a union over dual tests of the fixed cones. There is no requirement to list or identify vertices effectively.

Each coordinate of $`b_0`$ is at least $`1/(d-1)`$ since a coordinate zero on that basis would be proportional to $a$, which has no zero coordinates. Thus $`y_t`$ has positive entries. The word $V$ satisfies $`a^\top y_t=-t`$. Every word profile not proportional to $a$ has value at least $`1/(100(d-1))`$ at $`w_*`$ by integer losses on the basis, and remains positive at $`y_t`$ since pure losses are at most $d$. Proportional profiles are nonnegative multiples by the disjoint mask. By sign refinement every nonproportional profile stays nonnegative on the entire incident cone. Also $`a^\top y\le0`$ throughout it, so such a vertex never wins on a full mixture region.

There are both kinds of missing vertices for each $V$.

* At $`t=\epsilon`$ each incident vertex loses **strictly throughout** the simplex. Indeed $`\|y_t\|_\infty\le2`$, so its normalized $a$-pairing is at most $`-\epsilon/2`$. The diameter bound changes this by at most $`2d/K\lt\epsilon/2`$ on the nonnegative normalized cone, since $`\|a\|_\infty\le1`$. This excludes every actual mixture.
* As $`t\downarrow0`$, the incident face is constant for all sufficiently small positive $t$, by finiteness and affine dependence on $t$. Those vertices also win at $`w_*`$ by closure. Along actual mixtures $`(1-\alpha)w_*+\alpha w_D`$ their gaps are positive for $`\alpha\gt0`$, because the word loss is $`\alpha`$. They tend to zero with $`\alpha`$. All the payments below hold on this shared face and along these mixtures at once.

## 3. Every separate inward repair is expensive there

For the vertices at $`t=\epsilon`$ allow arbitrary vectors $`u_z`$ such that

```math
   u_z^\top w\ge0\ \text{on every mixture},\qquad
   z+(u_z-a_x)/M_{zx}\in H\ \text{for every word }x,
   \quad M_{zx}\gt0.                                                 \qquad (2)
```

This includes affine charges on the mixture image since the pair sum is fixed. It is the standalone repair tested in [the earlier boundary obstruction](payment.md#5-why-a-separate-payment-costs-exponentially-much). These requirements are feasible by the inward displacement there. Choose a vertex for each $V$ at $`y_\epsilon`$. Applying (2) to that test with the word $V$ gives

```math
  (1+\epsilon)u_z^\top w_*-\epsilon u_z^\top w_D\le-\epsilon.
```

Hence $`u_z^\top w_D\ge1`$. Normalize the charge by this value. Its reading at each tight basis mask is in $`[0,100(d-1)\epsilon]`$, by the positive weights in (1). Its reading at $D$ is one. The $d$ rows comprising this basis and $`w_D`$ are independent since $a$ vanishes precisely on the first block of those rows. On any other pure pair vector the normalized charge differs from $`a^\top w`$ by at most

```math
                         \delta=100 d^2 d!\epsilon.                    \qquad (3)
```

Indeed the coordinates of that vector in the row basis have absolute values at most $d!$ by determinant expansion and a nonzero integer denominator. The same bound holds throughout the simplex.

Use two pins in $V$ and an arbitrary subset of $m=r-2$ more labels, and pad each subset of the latter labels to a mask with fillers avoiding the pins. The normalized columns give a matrix within $`\delta`$ of $`g(|I\cap J|)`$ on the entire subset square. Repetitions of a chosen vertex would be allowed. Suppose a nonnegative factorization has width $`s\lt(3/2)^m`$. Normalize each nonzero product's column vector to maximum one, so its row vector is bounded by $2d$. At a disjoint entry some product contributes at least $`1/(2s)`$. For each product keep rows of value at least $`1/(2s)`$ and columns of value at least $`1/(4ds)`$. These rectangles cover every disjoint entry, and on them the matrix has value at least $`1/(8ds^2)\gt\delta`$ for sufficiently large $d$, by (3). They avoid every one-hit pair. The [Kaibel–Weltge count](https://arxiv.org/pdf/1307.3543v6#page=3) gives $`s\ge(3/2)^m`$, a contradiction.

This proves the exponential obstruction for **every** choice in (2) on just these strictly losing vertices. It does not depend on a margin at any actual winner or on a prescribed dictionary. The separation of the two payments in (2) is essential.

## 4. One polynomial refit, with all words and actual losses

Use the [contact criterion](contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. For a sublist of vertices we only need the contact implication when one of those vertices wins. Indeed on a homogeneous lift the finitely many conic generators then allow a common $`\gamma\ge1`$ making $`a_x^\top y+\gamma(t'-y^\top z)`$ nonnegative for each word and listed vertex. Supporting multipliers give fixed columns and preimages of the actual support graph give the row factors.

Use the comparison epigraph, with height $`t'`$ equal to the sum of all its positive maximum variables. At contact $`t'=h_H(y)`$ each variable is its true value by componentwise minimality of the comparison variables. This follows successively from their nonnegative dependence on earlier variables. All retained signals are linear expressions in these variables and $y$. Write $s$ for the first norm. Impose $`0\le y_e\le s`$ for every pair $e$. The following additional constraints are all homogeneous and linear. Use them for every pin $p$ and every copy, with separate variables and the same retained comparisons.

For $`i\ne p`$ let $`d_i`$ be an auxiliary variable, and write $`b_{pi,l}`$ for the first-round digit signals of the pair $pi$. With $`J=\{b+1,b-1,b-2,b-3\}`$, require

```math
 d_p=s,\quad 0\le d_i\le s,\quad
 s-\sum_{l\in J}b_{pi,l}\le d_i,\qquad
 d_i\le s-b_{pi,l}\quad(l\in J).
```

For $`e=ij`$ introduce four masses $`m^{ab'}_e\ge0`$, $`a,b'\in\{0,1\}`$, of total $`y_e`$. Their first marginal at one is at most $`d_i`$, that at zero at most $`s-d_i`$. Use the analogous caps for the second marginal with $`d_j`$. Finally impose

```math
       \sum_{e=ij}\sum_{a,b'\in\{0,1\}}
              \left(2-r(a+b')+Lab'\right)m^{ab'}_e\ge0.              \qquad (4)
```

**Actual mixtures.** At a genuine mixture take the true comparison values. For each copy, even at a fractional digit, $`d_i=s-\max_{l\in J}b_{pi,l}`$ satisfies the constraints. To show feasibility take independent binary labels with means $`d_i/s`$ and let $`m^{ab'}_e`$ be $`w_e`$ times their pair probabilities. These satisfy both marginal caps since $`w_e\le s`$. The left side of (4) is the expectation of $L$ times the actual mode $01$ loss, nonnegative by the fixed winner. This is a convex representation argument. The factors require no randomness. At zero take zero throughout.

**Contacts of the selected cones.** For nonzero $`y\in N_z`$ at contact, all entries are nonnegative by the extra constraints. Choose the pin of (1) and any genuine first-round copy. At $`y_t`$ the pin pair for $`i\in V\setminus\{p\}`$ has value at most $`(1+t)/100`$. For $`i\notin V`$ it has value at least $`(99/100)(r-1)/(3r-|V|)-t\gt1/4`$. Because $`1/4\lt\|y_t\|_\infty\le1+t`$, normalization followed by the diameter bound gives

```math
            y_{pi}/s\lt 1/16\quad(i\in V\setminus\{p\}),
        \qquad y_{pi}/s\gt1/5\quad(i\notin V).
```

For a genuine word in $`[K,2K]`$ all four indicated digits vanish exactly below $`K+K/8`$. The higher index $`b+1`$ covers the endpoint $2K$. Since the ratios have the above margins, $`d_i`$ must be $s$ on $V$ and zero elsewhere, regardless of the rounding parameter in that copy. Every pair mass is forced to its indicated bin. Thus (4) forces $`L a^\top y\ge0`$ at contact. Every word loss is now nonnegative by the cone signs from section 2. For full winning vertices this last conclusion already follows by the [exposed-list result](../../reports/2027-01-01-exposed-list.md).

There are $`d(d-1)+1`$ copies, so the extra cost over the supplied comparison epigraph is $`O(kd^3)`$ inequalities. One application of the contact criterion pays all covered columns on every mixture with one dilation, allowing arbitrary lift fibers, free equations and optimizer changes. The same inequalities work for all choices in (1) without any array of factors per $V$ or per vertex. There is no argument that on the other losing cones all negative profiles are forced by these four slots at some pin.

## 5. Checks and nearest comparisons

[Refit.lean](Refit.lean) verifies the interior-bit, diameter-margin, endpoint, vanishing-bin, marginal, normalization and rectangle-threshold steps. All seven axiom reports use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. [Exact checks](refit.py) include 729 pin-pair comparisons at one representative per size for $r=3,4,5$, with tight bases certified by full modular rank after appending a disjoint mask. They check all endpoint patterns at seven small bit lengths and the cap rule on a fractional grid, 2,664 checks in total. Another 252 entries compare (4) exactly with the expectation over the corresponding words. These fixtures check identities without instantiating the external graph. The cone applications, incidence, determinant bound, coverage and rank conclusions are by hand.

The [DENSE segment control](../om-dense/segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42` also uses consistent binary statistics to manage mismatches. Its simultaneous guarantee concerns a different supplied body on restricted price rows. This test keeps every mixture row and uses a restricted set of negative vertices on the specified $H$. The [earlier separately repaired example](../om-dual/exposed.md) uses an altered body and prescribed starting dictionary. Here the obstruction allows all displacements in (2) and the exact refit uses the original body. The external comparison signals are a material hypothesis. The [prior searches and limits](columns.md#checks-provenance-and-scope) apply, including incomplete coverage of Hexagon v1. Priority and independent review are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/refit.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Refit.lean")
node graph/github_math.cjs "$d/refit.md"
```
