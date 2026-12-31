# One prescribed pairing has the full cost of the paired height test

**Supervisor result on [signed reuse](../../../../../OBLIGATIONS.md).** Consider the [reduced two-hull test](anchor.md#a-consequence-even-for-the-balanced-family-alone), with no requirement that the output give the right answer. There are two changes to the hour-two picture.

1. Passing **one fixed chart** costs as much, up to polynomial overhead, as passing every pairing, spare choice and representative choice simultaneously. The common cost question reduces to two supports with opposite height parities that agree on the entire boundary of a pyramid's apex cone.
2. Even if the test passes everywhere, every physical maximum can have **only one height parity among its projected vertices**. The two original winning vertices that witness the test can have opposite parities and lose this property on taking projected extreme points.

Both statements are about the cost of necessary conditions. They assume a supplied witness when changing a graph. They supply no inexpensive witness for arbitrary lengths, no objective evaluation and no superpolynomial bound. The [sprint target](../../../SPRINT.md) remains **Open**.

## Three measurements

Fix $`n=2m+1`$, $`m\ge2`$, and $`d=2\lfloor m/2\rfloor`$. A chart comprises a matching within each bank, with one spare in each odd bank, and a retained endpoint in every pair. Use the first and second prices in [the paired test](paired-test.md). On **each individual maximum** take the successive faces there. Project to the anchor single and the retained singles and their mutual products. Height is the coefficient of the anchor single.

Write $`p(x)`$ for singles and pair products of a $d$-bit word, $`C_d`$ for their hull and $`h(y)=h_{C_d}(y)`$. At every price $`(\alpha,y)=(h(y),y)`$ in the chart, some physical maximum must have two vertices of its successive face which both maximize after projection and whose heights have opposite parity. The choice can change with the price. The vertices are taken **before projection**. This is the two-hull equality by [the maximizing tuple argument](anchor.md#a-test-of-all-directions-using-two-convex-hulls). Neither reach nor priority in the graph order is prescribed.

Let $`T_1(m)`$ be the least count for one **specified** single chart and $`T(m)`$ the least count to pass them all. The quantifiers include every real direction on the indicated boundary, including ties. These face conditions came from parity at all signed integer prices. The only inputs are prices and zero. Charge each physical binary maximum and addition once, with exact values, arbitrary depth, repetition, sharing, unused gates and complete redesign. Allow any lattice $Q$ in $`C_n+2Q`$ at no separate charge in the original problem.

Define $`J(d)`$ on just the projected inputs $`(\alpha,y)`$ and zero. Count one graph with two distinguished wires $U,V$. A formal term is a slope obtained by union at maxima and all pairwise sums at additions, including independent choices when an input repeats. Require

* every formal term of $U$ has even height, and every formal term of $V$ has odd height,
* $`U(h(y),y)=V(h(y),y)`$ for every $y$.

The boundary is prescribed by the test. No value of $h$ is supplied as an extra wire, and agreement elsewhere is unrestricted. There is no requirement that the sign change across the boundary. Then

```math
 J(d)\le O(T_1(m)+1),\qquad
 T_1(m)\le T(m)\le S(2m+1),\qquad
 T(m)\le O(J(d)+m^4).
```

The middle inequalities follow by restriction and [the original necessity proof](anchor.md). All constants are absolute. The rightmost bound will also have the projected-vertex failure above. In particular, simultaneous routing over these pairings cannot by itself create a superpolynomial separation.

## From one chart to two parity classes

Restrict the graph twice. A strict maximum at either stage keeps its winning child. If the two restricted child values tie, keep the maximum of their remaining faces. Project by setting the discarded input directions to zero. This tracks every original wire, including the ones now identified with children. A vertex before projection comes from a formal term, so its image is still a term even if it becomes an interior point.

Sum the restricted wires corresponding to all original physical maxima, each once. At every required price this sum has a maximizing formal term of **each** height parity. Change the term at the witnessing factor and leave all others fixed. This use of independent choices describes the Minkowski sum exactly, also with shared ancestors. It charges at most one further addition per original maximum.

Split the terms at each wire by height modulo two. At a maximum take the union within each class. At a sum the class $i$ is the union over $`j\in\mathbb F_2`$ of sums of classes $j$ and $`i-j`$ of its children. Missing classes are omitted, with no infinite constant. Each present class uses a constant number of gates per old gate with all uses shared. Both classes at the final sum are present, and both have the same support on the specified boundary. This proves the first inequality. The step from vertices to formal terms is one-way here. The reverse direction below uses genuine vertices again.

## Routing the inputs at the two prices

Take any supplied pair witnessing the conditions for $`J(d)`$. We first specify linear readings needed on the successive faces. The same fixed physical graph will realize these readings locally at all the given prices. Use $a$ for the anchor, $s_i$ for ordinary singles and $`f_{ij}`$ for ordinary pair prices. At the first price these are $`m^2,2m-1,-2`$ respectively. At the second price they are $m$, one on the paired singles, and minus two on the matched edges with zero on the other pairs. The off spare has single price minus one, the on spare one. Neither spare will be selected.

List the matched edges in lexicographic order as $`e_1,\ldots,e_d`$, indexing the first bank before the second. Choose a fixed position $z$ in the second bank. There are **two** trials, one for each endpoint $i$ of $`e_1`$. Put $`g=f_{iz}`$. The desired readings are

```math
 \begin{aligned}
 \alpha' &= a-ms_i-\binom m2 g,\\[0pt]
 y'_l &= \sum_{u\in e_l} s_u-2s_i,\\[0pt]
 y'_{lk} &= \sum_{u\in e_l,\ v\in e_k} f_{uv}-4g \qquad (l\lt k).
 \end{aligned}
```

All vanish at **both** prices. In particular $`m^2-m(2m-1)+2\binom m2=0`$. In the trial where $i$ is discarded, projection removes $`s_i,g`$. Exactly one single per edge and one product per edge pair survives. Hence this trial reads the chart price **identically**, whatever the other representative choices. The other trial need not work. This is why it would be unsafe to use one preselected reference single. The ordering just relabels the bits of $`C_d`$.

### How the edges are selected

The graph has to be fixed before the pairing. Here is the cost of these local readings. Signed expressions below stand for differences of positive wires. The [pair arithmetic](../../../TRANSFER.md#1-the-two-algorithmic-implications) adds components at sums and uses

```math
       \big(\max(P+S,R+Q),\,Q+S\big)
```

at a maximum of $`P-Q,R-S`$. Negation swaps slots. Thus the only physical gates are the allowed two kinds.

Fix any cross-bank field $`f_0`$. For each possible within-bank edge $e$ put $`p_e=f_0-f_e`$, let $`P_e`$ be its inclusive prefix sum in the fixed order, and $H$ the total. All vanish at the first price. At the second, $`p_e`$ is two for a match and zero otherwise, and $`H=2d`$. For the $l$-th slot the three forms

```math
 2d p_e-H,\qquad 2d P_e-(2l-1)H,\qquad (2l+1)H-2d P_e
```

are all positive exactly for $`e=e_l`$. None is zero. Indeed after division by $`2d`$ the last two test whether the even prefix count lies strictly between $`2l-1`$ and $`2l+1`$.

For a difference $v$ vanishing at the first price with second value in $`[-2,2]`$, use for each of the three forms $L$ in succession

```math
               \max(v+4L,0)-\max(4L,0).
```

At the first price all compared differences vanish. At the second price the choices are strict. On a neighborhood this passes the whole linear form for positive $L$ and gives zero for negative $L$. This remains true at the next comparison. Denote the three successive operations by $`M_{l,e}(v)`$. Strictness concerns the differences of the two physical arms, so the face argument works in the pair representation. The selector wires need no anchor single or anchor-pair fields.

For $`j=1,2`$ write $`e[j]`$ for the $j$-th endpoint. Recover each slot single by adding to a fixed ordinary single $`s_0`$ the sum over $e$ of $`M_{l,e}(s_{e[j]}-s_0)`$. For the products share the intermediate readings

```math
 Z_{u,k,j}=\sum_{h:\ u\notin h} M_{k,h}(f_{u,h[j]}-f_0).
```

At most one difference survives in each, still bounded by two in absolute value at the second price. For $`l\ne k`$, the reading of the pair of endpoints $`e_l[i'],e_k[j]`$ is locally

```math
             f_0+\sum_e M_{l,e}(Z_{e[i'],k,j}).
```

The matched edges are disjoint. For the reference field $g$ use $`f_0+Z_{z,1,j}`$ for the chosen endpoint $j$. These equations are identities of linear forms after the two restrictions, so they hold for **all** further projected directions, including arbitrarily large ones. No uniform perturbation radius over unbounded directions is asserted.

There are $`O(m^3)`$ tests of slot and edge, each with coefficients of $`O(\log(m+1))`$ bits prepared by doubling and addition. The two successive product sums each use $`O(m^4)`$ applications of already prepared tests. All inputs of these tests satisfy the stated bounds. The two trials together cost $`O(m^4)`$ gates before inserting the supplied graph.

## Restoring actual vertices and hiding them under projection

In each trial substitute the readings into the supplied graph using pairs. Keep only ancestors of its two distinguished wires. Every such source wire has a single parity of formal heights. Otherwise the two terms of different parities could be propagated to a distinguished wire along any fixed path by making the same sibling choices at all sums. The formal expansion permits these choices even with repeats.

In the physical realization, only the positive slot of the anchor reading needs the original anchor single, once. All other input slots have height zero. Throughout the supplied graph every negative slot is obtained by addition of negative slots and has height zero. At each positive slot the terms have the same height parity as their source terms, by the two gate identities. The intermediate cross sums at a maximum have this same property. Thus **every earlier physical maximum** has one formal height parity. This reasoning holds for both trials, including the one using a retained reference.

Write the two output pairs as $`(U_+,U_-)`$ and $`(V_+,V_-)`$. Take the ordinary positive wires

```math
                  A=U_++V_-,\qquad B=V_++U_- .
```

Their formal heights are respectively even and odd. Their difference is precisely the substituted difference $`U-V`$. At the first price, then at the second on that face, they tie because all readings vanish and the source is homogeneous. On further restriction to a required chart boundary they tie in the successful trial by the hypothesis on $U,V$. More explicitly, evaluate first at the first price plus a small positive multiple of the second and then add a sufficiently smaller positive multiple of the projected direction. In the successful trial the readings are exactly this last multiple times the projected direction. Finiteness makes those successive comparisons the comparisons of successive faces.

Use two distinct anchor-pair prices $`z_0,z_1`$, unused so far. They agree at both prices and disappear in every projection. Finish each trial with

```math
         F=\max\big(\max(2A,2B)+z_0,\ A+B+z_1\big).
```

At every required price in the successful trial, both outer arms maximize. They lie in separate tag levels, with $`z_1`$ coefficients zero and one. Each nonempty exposed tag level is itself a face, and contributes a vertex of the successive unprojected face. The first level has only even vertex heights, the second only odd ones. Thus the individual-vertex requirement really holds, irrespective of hidden formal terms in the source.

After projection, in **either** trial, the mixed arm adds nothing to the hull. In support notation $`A+B\le\max(2A,2B)`$ everywhere, and the tags disappear. Indeed both levels survive the first two restrictions and the same identity holds for their projected faces. All projected vertices of $F$ therefore come from the doubled first level and have even heights. The inner maximum is already even. Together with the earlier slot calculation this gives a single height parity among projected vertices at **every** physical maximum. In particular no projected maximum has odd length at a generic apex wall, since the primitive edge has unit height difference.

Each supplied gate costs a constant number of physical gates in each of the two trials, with unrestricted reuse. For the two trial wires $`F_1,F_2`$, take $`2(F_1+F_2)`$ as output, costing two more additions and giving even parity everywhere. The result has the claimed cost and passes the required two-hull test with no output guarantee. This graph is invalid for the original task, for instance at a single positive unit price with other prices zero.

## Remaining charge and comparison

The first missing bound is now precise. Proving $`\log_2(J(d)+2)\ge c d^\delta`$ for some absolute $`c,\delta\gt0`$ and all sufficiently large even $d$ would give the target for $S$ by the first two inequalities, using zero prices on unused bits for intervening lengths. The last inequality makes that growth claim equivalent to the corresponding one for $T$ up to the constants. A family of inexpensive opposite-parity contacts on the full boundary would defeat the paired obstruction. It need not resolve the original size question.

The distinction from [SUM's direction test](../tickets/po-sum-centers/sections.md) at `406b8bf2878f91e4dabd81ea953d02fdd3c0aba8` is essential. At a generic simple wall in $d$ bits, a tied $`\max(U,V)`$ has nonzero exposed direction since some maximizing slopes differ in parity. This gives directional coverage there. The reverse argument would have to recover opposite heights. Doubling all raw inputs preserves directions and destroys that property on the supplied graph. In the present result even the original vertex test can pass while all the projected endpoints lose the parity change.

The earlier [formal crossing argument](../tickets/po-sum/crossing.md) and [invisible padding](../tickets/po-glue/loops.md) distinguish co-winning terms from extreme points. The [paired test](anchor.md) at `2de14f5184095ff3a06eb16240f82d47e2ebc864` already uses individual heights, and [continuous sections](sections.md) at `51f174361ea3579bee325dd25f2e951da7282bc4` use both centers. [Earlier selector payments](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/mixtures.md) route bounded quantities by price-dependent tags. Here the switches have strict margins on the second face and pass whole linear forms. The separate tag levels recover original vertices without assuming their projections extreme. These are comparisons to published evidence. Priority and independent review remain open.

**Verification.** [Exact checks](contacts.py) cover 469 pairings, 18,184 charts and 295,220 switch trials for $`2\le m\le6`$, plus 3,969 pairs of formal term sets and 7,744 height and tag trials. [Lean](Contacts.lean) checks the parity split through both operations, the class support implication, selector margins, signed comparison, centering, tag equality and projection identities and the pure-level convexity step. The physical graph induction, the use of successive faces, the preprojection vertex argument and asymptotic accounting are written proofs. No external compilation or class premise is used.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/contacts.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Contacts.lean")
node graph/github_math.cjs "$r/contacts.md"
```
