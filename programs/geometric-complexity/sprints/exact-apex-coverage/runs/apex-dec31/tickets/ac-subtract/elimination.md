# Removing many apex differences from a proposed full sum

**Author theorem for [faces](../../../../../../OBLIGATIONS.md).** Suppose a full correlation summand on $m$ bits is justified by an auxiliary polytope $Y$ and $r$ uses of the exact apex subtraction identity. Allow a different sequence of face restrictions and projections for each use. In the positive combination specified below, **a single projected face of $Y$ already has a full correlation summand on $`m-\lceil\log_2(2r+1)\rceil`$ bits**, whenever this is positive. No additional inequalities are required. In particular polynomially many such uses can save at most logarithmically many bits in this transfer. The result concerns the proof of a full sum from the guaranteed differences. It leaves open how the physical wires themselves might pay for such a sum.

## 1. Statement and payment

Write $`C_m=\mathrm{conv}\{p(x):x\in\{0,1\}^m\}`$ in the single and unordered distinct pair coordinates, with no separate apex. All polytopes are nonempty and real. Let $`h_E`$ denote support. On this same price space take $r$ functions, each of the form

```math
             \phi_i(w)=(\langle t_i,w\rangle-h_{B_i}(w))_+,               \qquad (1)
```

with arbitrary polytopes $`B_i`$ and points $`t_i`$. Allow also concave functions at no charge. Form $G$ from these and affine functions by any finite acyclic graph of finite, jointly concave, coordinatewise nondecreasing operations. This includes nonnegative weighted sums and minima with arbitrary sharing. Count each different input (1) once, even if its suppliers coincide with those of $Y$. Re-evaluating the same input at different linear transformations may create different functions (1).

Suppose on **all** prices

```math
                       h_Y+G-h_{C_m}\quad\text{is convex}.              \qquad (2)
```

For every split $`m=q+\ell`$, $`q\ge0`$, $`\ell\ge1`$, there is an explicit linear projection $`\Pi`$ and $`2^q`$ specified prices $`u_j`$ independent of all the data in (2). For at least $`2^q-2r`$ indices there is a polytope $`J_j`$ with

```math
                        \Pi(Y^{u_j})=C_\ell+J_j .                       \qquad (3)
```

Superscripts denote complete exposed faces. The count is of indices, with no assertion that the faces of $Y$ are distinct. A lift of $Y$ with $b$ inequalities gives a lift of the left side with $b$ inequalities by one face equation and an output map. No lift of $`J_j`$ is asserted. For $`2^q\gt2r`$, the [reviewed face count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) in particular gives

```math
             b\ge\lfloor\ell/2\rfloor\log_2(\lceil\ell/2\rceil !).
```

If $Y$ is a wire or an accounting sum of maximum polytopes of one graph, its projected face is available as a wire or an accounting sum of wires, respectively, with at most the original number of physical maxima and $`O(m)`$ additional binary sums. The projection below is chosen for precisely this guarantee. There is no price-dependent choice of graph once the index is fixed.

### Why this tests exact subtraction

For each covering graph the [exact identity and its common images](flags.md) read $`A_i+B_i=D_i+T_i`$, with $`A_i`$ paid by the original wires. Thus $`h_{A_i}-h_{D_i}=h_{T_i}-h_{B_i}`$. The right side is (1), zero, or a linear function minus $`h_{B_i}`$. The theorem applies, for example, if a proposed full positive sum has the certificate

```math
            Y+\sum_i\lambda_i A_i
             = C_m+J+\sum_i\lambda_i D_i,\qquad \lambda_i\ge0.           \qquad (4)
```

Here $J$ is any polytope. Different graphs, arbitrary flags, scaling, translations and reuse of the same graph are allowed. Any further common restrictions on (4) preserve this setup whenever the restricted target is again a correlation hull up to translation. An unpaired fraction of a paid aggregate on the left can go in $Y$. There is no assumption of independence or disjoint suppliers. The conclusion locates a sufficient auxiliary body, without adding its cost to other costs that may overlap.

With $Y$ a point, (4) cannot supply $`C_m`$ at polynomial $r$. With an auxiliary $Y$, (3) puts the [CONES positive lift requirement](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) back on a face of that auxiliary up to the stated loss. A full correlation sum also yields a sum for the pyramid on one fewer bit by exposing the face where an extra bit and every payload bit have product zero. This does not produce the two supplied lifts in the tagged model.

## 2. A line exposing whole smaller correlation hulls

Regard the first $q$ bits as a nonnegative binary integer $X$ and the last $`\ell`$ as a binary integer $Z$, both in increasing order of place value. Put $`H=2^\ell`$. Use the affine line of prices with scores

```math
              u(t)\cdot p(x)=2HtX-HX^2+(t-X)Z.                         \qquad (5)
```

Squares of bits are bits and all other products are present, so these are linear functionals on the display. The direction $v$ has score $`2HX+Z`$. For $`0\le j\lt2^q`$ integral, let $`u_j=u(j)`$. The deficit from $`Hj^2`$ equals

```math
                 H(j-X)^2-(j-X)Z .
```

It vanishes exactly at $`X=j`$ since $`0\le Z\lt H`$. In particular all tails survive. Project to the tail singles and internal pair coordinates, **adding $`2HX`$ to the least significant tail single**. Write $f$ for its output coordinate vector and $d$ for the linear price reading the tail integer. On the whole ambient space and on the selected faces respectively,

```math
       \Pi^\top d=v,\qquad
       \Pi(C_m^{u_j})=2Hj f+C_\ell .
```

The linear contribution $`(t-X)Z`$ in (5) makes the transverse price $d$ separate every pair of tail vertices. Simply exposing free tails by a price depending only on $X$ loses this property.

## 3. At most two exceptions per difference

For input (1) put $`g_i=\langle t_i,\cdot\rangle-h_{B_i}`$, a minimum of linear forms $`\langle t_i-b,\cdot\rangle`$ over vertices $b$ of $`B_i`$. Mark the first and last index, if present, for which $`g_i(u_j)\ge0`$. At every unmarked index $j$, (1) is concave along each line parallel to $v$ inside a neighborhood of $`u_j`$.

If $`g_i(u_j)\ne0`$, locally the input is zero or concave. Otherwise there are earlier and later indices with every defining linear form nonnegative. Each form vanishing at $`u_j`$ must have zero slope in direction $v$, by linearity between those two indices. These forms alone determine the minimum throughout a neighborhood, by finiteness and the strict gaps to the others. Their minimum and its positive part are constant along $v$ there. This treats a whole interval of equalities, isolated ties, lower-dimensional images, and arbitrarily many simultaneously active forms.

At a common unmarked index intersect the finitely many neighborhoods and take a ball inside. The same directional concavity holds for $G$ on this ball by induction. Indeed the coordinatewise concavity inequalities for the inputs pass through a nondecreasing operation, then joint concavity applies. Unrestricted fan-out does not change the union of the marked sets. From (2), $`h_Y-h_{C_m}`$ is convex along lines parallel to $v$ on that ball.

## 4. From a single direction to a full summand

Let $`U=\Pi(Y^{u_j})`$. Fix any three equally spaced prices $`w-\tau d,w,w+\tau d`$ in the tail space. At all three use $`u_j+\epsilon\Pi^\top w'`$ with one sufficiently small $`\epsilon\gt0`$. For $`E=Y,C_m`$, the finite vertex sets give exactly

```math
 h_E(u_j+\epsilon\Pi^\top w')=h_E(u_j)+\epsilon h_{\Pi(E^{u_j})}(w').
```

The three prices upstairs are in the ball and aligned along $v$. Subtract the constants, cancel the linear translation, and divide by $`\epsilon`$. Thus $`F=h_U-h_{C_\ell}`$ is midpoint convex on every line parallel to $d$, hence convex there by continuity. No uniform neighborhood size in the graph, tail price, or original margin is used.

**Directional test.** For arbitrary polytopes $U,V$, if $d$ takes distinct values on the vertices of $V$, convexity of $`h_U-h_V`$ on all lines parallel to $d$ implies global convexity. Use the arrangement of distinct within-body vertex tie hyperplanes of $U$ and $V$. At a generic crossing of one hyperplane oriented by normal $n$ from the negative to the positive side, the gradient difference is $`c n`$ by continuity. If $`h_V`$ is locally linear then $`c\ge0`$ by convexity of $`h_U`$. Otherwise this hyperplane ties two distinct vertices of $V$, hence $`n\cdot d\ne0`$. The slope jump on the parallel test line is $`c|n\cdot d|`$, including when the line traverses the crossing backwards. Again $`c\ge0`$. Therefore along a segment meeting one hyperplane at a time all slope jumps are nonnegative. Such endpoint pairs are dense by the finite arrangement, so continuity proves convexity on every segment.

Apply this to $`V=C_\ell`$. A convex homogeneous piecewise-linear function is the support of the convex hull of its chamber gradients. Each gradient gives a global minorant and some chamber closure attains equality at each price. This proves (3) with no scaling.

**Physical charge.** A common exposure at $`u_j`$ keeps every sum and, at a strict comparison, replaces that maximum by its winning child. At ties retain the maximum. This computes all wire faces simultaneously, including discarded ones. Compose with $`\Pi`$ by substituting tail coordinates, zero and the multiples $`2H\,2^i`$ of the first tail single at prefix singles. One shared chain of doublings suffices. For a sum of $g$ old maximum polytopes retain the corresponding restricted wires with their multiplicities, even when some have become aliases. A single aggregate wire, if needed, costs at most $`g-1`$ additional sums for $`g\ge1`$ and no additional maxima. This last summation can be omitted when the aggregate is used only for accounting. The result after restriction need not equal the sum of the remaining physical maximum polytopes once each.

## 5. A finite check on how much other curvature is needed

There is a separate test with error for (2). Use the parabolic prices with score $`2tZ-Z^2`$ for the whole $m$-bit integer $Z$. At the endpoints and midpoint of $`[i,i+1]`$, $`0\le i\lt2^m-1`$, the target supports are $`i^2,(i+1)^2,i^2+i`$, respectively. The sum of endpoint values minus twice the middle value is one. Adding any convex function cannot decrease this. Error strictly below $`1/4`$ at each test preserves strict positivity.

For a concave function $g$ on the line, $`(g)_+`$ can have strictly positive such difference only across a transition between a positive endpoint and a nonpositive endpoint. Both endpoints positive would preserve the concavity inequality, and two nonpositive endpoints give zero after clipping. The positive integer samples form an interval, so there are at most two transitions per input. Every common cell without such an exception passes the concavity inequality through the allowed operations. Consequently, if the proposed left side $`h_Y+G`$ approximates $`h_{C_m}`$ plus a convex function at those tests, and $a$ cells have strictly positive difference for $`h_Y`$, then

```math
                              2r+a\ge 2^m-1.                             \qquad (6)
```

This finite test alone gives no physical lower bound from the number of bends. The [folded polygon](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/identified-inputs/saturation.md) illustrates shared production of exponentially many. The stronger conclusion (3) needs exact local control of *all* nearby prices.

## 6. Scope and reopening condition

The theorem allows arbitrary unrelated bends in $Y$. It uses no assumption on a witness count, terminal comparison, or supplier separation. A gap used with the opposite sign is a genuine change. Expose the original identity at the height price, project horizontally and obtain $`h_A-h_D=-h_C`$. Negating this one difference would already supply the whole base. That operation uses $D$ on the positive side. [The residual test](caps.md) shows why its cost needs independent justification. Feeding two previously computed functions to an unrestricted maximum can also create fresh positive bends. Neither operation is covered by concave nondecreasing processing of (1).

Thus the opening question has a precise failure even when the transformations differ and their number is polynomial. To use the original graph beyond these identities one must control a term left in $Y$, or an operation outside the stated combination, at the actual physical cost. The theorem neither excludes polynomial $`L(k)`$ nor constructs such a family.

## Provenance and verification

Project citations use `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The parabolic samples and tolerance method have predecessors in [the folded lift](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md#accounting-for-one-network) and the [sharp polygon count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/identified-inputs/saturation.md). Compare the weak-summand criterion in [Castillo et al., v3, Theorem 3.3](https://arxiv.org/pdf/2009.07252v3#page=5). Here the argument for the unscaled summand and the directional test is given above. The tilted prefix line, removal bound and its application to the apex identity are author arguments. Priority and independent verification remain open.

[Prefixes.lean](Prefixes.lean) checks the exposing deficit, direction, distinct tail values, simultaneous extremal exclusions and flat tied rows, the face midpoint algebra and the oriented jump sign. [Intervals.lean](Intervals.lean) checks the finite test, including the interval argument, closure under positive sums and minima, integer support inequalities, tolerance and counting under the stated preservation condition. All eighteen reports use at most `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Geometry of the display, the finite arrangement, face specialization, cost and general composition remain written arguments.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract
for f in Prefixes Intervals; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d/elimination.md"
```
