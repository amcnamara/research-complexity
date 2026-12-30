# The same suppliers can feed the winning comparison on every wall

**Counterexample to a joint charge based on reversals.** In dimension $`d=\Theta(m)`$ one binary cardinality join has minimum signed cost $`\Theta(d\log d)`$. Even **every minimum graph** has $`\Omega(d\log d)`$ common reversals on exponentially many walls, with one price limit. A second, projected matching example at the same cost gives the stronger path test. Each counted supplier has a nonzero signed coefficient in the **same genuine edge comparison** at both samples on every wall. Each is essential against either fixed-slot replacement. The latter assertions concern an exhibited order-optimal graph. Minimum size is not claimed for it.

## Shared endpoint face

Use a pyramid with apex zero and opposite face a product of a triangle and an $m$-cube. In prices $`u=(s,a_1,a_2,v)`$ the nonapex support is

```math
 R(u)=s+\max(0,a_1,a_2)+\sum_{i=1}^m\max(0,v_i).
```

Thus the endpoint support is $`\max(0,R)`$. A nonapex vertex is a pair consisting of one triangle label and one binary word. There are $`3\cdot2^m`$ edges from zero. To expose a chosen edge give its label score zero and the other labels score minus one, then subtract the first label score from all three. Use signs $`\pm1`$ for the cube bits and adjust $s$ to give $`R=0`$. The nonapex winner is unique. For two nonapex vertices that differ only in label or in one bit, tie the two relevant choices instead. This exposes the triangle with zero. In particular for each word there are three pairwise adjacent walls. Edge prices interpolate to these seams as in [the transport proof](common.md#moving-the-same-records-across-walls).

Add a separate apex priced $r$ above each example. Take the common limit $`w_0`$ given by $`r=-1`$ and all other prices zero. All displayed samples give directions in the other coordinates. Multiply them by the same positive step tending to zero. The separate apex loses on all the routes.

## Binary cardinality join under arbitrary redesign

For $`x\in\{0,1\}^m`$ let $`k=|x|`$ and append the ordinary binary digits $`\beta(k)`$ of $`k^2`$, padded to $`\lceil\log_2(m^2+1)\rceil`$ bits. Let $B$ be this binary hull. The whole target is

```math
 \max\{r,0,R(u),t+h_B(p,h)\}.
```

All target coordinates are binary in vertex space. To see $`N(B)\ge m!`$, give bits in an arbitrary order costs $`1,3,\ldots,2m-1`$ and reward the appended bits by their binary value. At size $k$ the cheapest subset is the unique prefix costing $`k^2`$. All prefixes tie at zero, and their successive differences recover the order.

For arbitrary real $`p,h`$, sort $p$ decreasingly and take the largest of the $`m+1`$ prefix sums plus $`h\cdot\beta(k)`$ at length $k$. Every subset tied across a sorting cutoff has the same value and every best size is allowed. By the [AKS comparator bound as recorded by Goemans, page 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=3) this uses $`O(m\log m)`$ binary maxima including the last maximum over sizes. A comparator's low output is the input sum minus its high output. No sorting or branch selection is free.

At $`w_0`$ the winning face is exactly the join in [the common-face argument](common.md#counting-signs-over-one-flat-face). Its dimension parameter $`w=\dim(p,h,t)`$ is $`m+O(\log m)`$. Equations (1) and (2) there give $`\log M\ge\log(m!)-O(m\log\log m)`$ and $`\Omega(m\log m)`$ common strict oppositions **for any graph of the stated order**, since $`M\le2^G`$. This proves both claims about minimum cost and common reversals. The estimates also apply to the homogeneous limit at uniform finite absolute error on all prices, with original strict signs after dilation. The exact graph supplies the matching upper bound.

One explicit choice in the sorting implementation uses two permutations of $`1,\ldots,m`$, $`h=0`$ and $`t=-2m^2`$ for $`m\ge2`$. The base loses even on the entire segment. A sorting network has distinct strict records on the $`m!`$ permutations since a fixed record permutes the inputs bijectively and the sorted list is fixed. Equation (2) for these binary records supplies two permutations reversing $`\Omega(m\log m)`$ sorting IDs. Precisely the same comparison pairs and times apply to every edge and seam because the sorting inputs are independent of $u$.

## A nonzero route to the pivot

The preceding counting argument does not assert that a particular comparison affects the decision between the two endpoint winners. Here is a direct test. Take strictly decreasing positive weights $`w_i=m+1-i`$. The support

```math
 B(p)=\max_{\pi}\sum_i w_i p_{\pi(i)}
```

is that of a projected perfect bipartite matching with row weights fixed and column prices arbitrary. With column marks $c$ allow a parallel edge charging an extra $`w_i c_j`$ for row $i$ assigned to column $j$. The second support is $`B'(p,c)=B(p+c_+)`$, taking the positive part entrywise. The prices do not range over independent entries of a full assignment matrix. An exchange of an inverted pair strictly improves the matching when the two prices differ. Sorting therefore computes both supports exactly, with all ties allowed.

Use $`C=\max_j c_j`$ and independent prices $`t,t'`$. Consider the following support, with an ordinary maximum of translates corresponding to the displayed alternatives.

```math
 f=\max\{r,0,R,R+C,t+B,t'+B'\}.
```

Evaluate both matching supports with two copies of the same sorting network. Compute one hinge $P$ and use it as follows.

```math
 P=\max(0,R+B-B'),\qquad
 f=\max\{r,P,R+C,t+B,t'+B'\}.                                   \qquad (3)
```

Indeed $`B'\ge B`$ and $`B'=B`$ if $`C\le0`$. In the latter case $`R+C\le R`$. If $`C\ge0`$, then $`R+C\ge R\ge R+B-B'`$. This proves (3) including equality cases. All affine costs are free, and $G$ counts each binary maximum once. The two copies use different IDs. Including all other operations gives $`G=O(m\log m)`$ in $`d=\Theta(m)`$ prices. Conversely the $`m!`$ unmarked matching vertices can each win alone by choosing distinct prices and a large $t$. An affine substitution has only one output gradient. Every open winning region contains an open patch of one substitution by finite polyhedrality. Hence $`2^G\ge m!`$ for any exact graph.

Fix $`c_j=-1`$ throughout and take $`t=-3m^3`$, $`t'=-4m^3`$. Use the same two permutations as above and the same endpoint prices. All three outside competitors $`R+C,t+B,t'+B'`$ lose strictly, including on the segments. At each open-wall sample the scalar locally equals $`\max(0,R)`$ where $R$ is one fixed linear form. Changing $s$ either way changes the selected slot in $P$ and the scalar has the true edge jump there. The same physical $P$ works for **all** spokes. The comparison difference $`R+B-B'`$ is identically $R$ in this region.

To measure upstream use, freeze every strict sorting choice at a sample. Treat one physical high output as receiving an independent additive perturbation **after** that maximum. Include its use in the low output as well. Sum all signed paths from there to the comparison difference of $P$. Downstream frozen comparators are permutations of their two wires, even when implemented by subtraction. The two affected wires therefore reach distinct final ranks $`i,j`$ with perturbations $`+\delta,-\delta`$. The total coefficient in the gap is

```math
 w_i-w_j\quad\text{or}\quad -(w_i-w_j).
```

It is nonzero in each copy at both samples. This argument is unchanged on the triangle seam because the matching inputs are fixed as $u$ varies. Each copy reverses the same sorting positions across the two samples, so the **union of the two lists of physical IDs** is shared across all walls. The input perturbations of the two copies are correlated on this region. Their combined effect on the gap cancels, even though the individual node coefficients survive.

Choose a sorting network of minimum comparator count allowing free wire permutations. Replacing any one physical maximum by either fixed input would turn that comparator into a fixed permutation. If the network still sorted, it would contradict minimality. Failure occurs on some distinct permutation by rank invariance and continuity. Strictly decreasing weights then give a strictly smaller dot product. Choose $`c_j=-1`$ and make the affected support the unique dominant alternative by raising only its independent price $t$ or $`t'`$ far enough for both computations. The scalar becomes wrong. Positive scaling also gives failures arbitrarily near $`w_0`$. Thus the counted suppliers cannot be removed one at a time by fixing a slot. The matching alternatives serve a real global purpose. Nevertheless the first displayed expression for $f$ gives a redesign in which both matching alternatives are inactive on the selected walls. A nonzero coefficient in this pivot is a property of the implementation.

## Exact three-wall assignment and replay

For $`m=4`$ compare wires in the order $`(1,2),(3,4),(1,3),(2,4),(2,3)`$, with high first. Label them $`A_1,\ldots,A_5`$ and their marked copies $`B_1,\ldots,B_5`$. At every one of the three label walls for a fixed word, and also every other spoke, use the following table. The signs in each copy refer to first input minus second input.

| Column prices | Signs in each copy | Coefficients of the five unmarked IDs in the pivot gap | Marked coefficients |
|---|---|---|---|
| $`(1,3,2,4)`$ | $`(-,-,-,-,-)`$ | $`(2,2,1,1,1)`$ | $`(-2,-2,-1,-1,-1)`$ |
| $`(4,3,2,1)`$ | $`(+,+,+,+,+)`$ | $`(1,1,2,2,1)`$ | $`(-1,-1,-2,-2,-1)`$ |

The union has ten members for three walls and still ten for all 48. If one additionally asks for a prior comparison feeding each reversal, the last three positions of either copy have the first two as ancestors. More generally only $`O(m)`$ first comparators can see exclusively raw wires. All sorter-to-pivot paths, including their upstream prefixes, belong to one fixed graph independent of the wall.

Run `python3 -B routes.py` here. [The check](routes.py) tests every order and fixed-slot replacement in one four-wire network, all 120 frozen coefficients per copy, 32,805 guard comparisons including ties against direct marked and unmarked matchings, 243 binary cardinality cases and all 24 prefix faces. It also samples 2,160 spoke and seam cases using alternative losing offsets, with both copies and the cardinality branch. The sign table follows from direct integer propagation. [Guard.lean](Guard.lean) verifies the guard identity, pivot tie and the signed perturbation calculation under the indicated inequalities and distinct weights. Use the [Lean command](common.md#scope-and-checks) with `Guard.lean`. All four axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The network, asymptotic and geometric claims are human arguments.

For $k$ walls with $L$ common reversals, their incidence multiplicity is $`\rho=k`$ and the charge $`kL/\rho`$ is just $L$. In these examples even an arbitrary choice of lists cannot certify a diverging factor by counting distinct comparisons, since the *entire graph* has order $`d\log d`$ cost. This resolves the proposed implication for these observations. The first gap for $`C_n`$ is forcing additional distinct comparisons through a property that survives redesign and rules out this sharing. Neither example supplies a cheap graph for $`C_n`$.
