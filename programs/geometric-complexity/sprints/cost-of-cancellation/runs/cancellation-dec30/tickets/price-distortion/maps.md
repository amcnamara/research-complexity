# The cost of transporting prices and ties

ROBUST · [Common host](host.md) · [Value bound without exact prices](tube.md)

Use $X$ for the hull of the $M$ readings in [the host proof](host.md#inputs-and-scope), normalized by four. Write $`\mathcal B_k(B)=[-B,B]^k\cap\mathbb Z^k`$ for an integer price box. All price conversions below are fixed before prices, use no randomness and take no optimizer as input.

## Two exact maps

Let $`Y=TX+c`$ with $T$ a real $`p\times M`$ matrix and $`LT=I_M`$. Put $`A=\lVert L^\top\rVert_{\infty\to\infty}`$ and $`C=\lVert T^\top\rVert_{\infty\to\infty}`$. These are maximum absolute **column** sums of $L$ and $T$, respectively. For rational matrices take positive integers $g,h$ clearing the entries of $`L^\top,T^\top`$, respectively. The support identities are

```math
\begin{aligned}
w\longmapsto q=gL^\top w,\qquad h_X(w)&=(h_Y(q)-c\cdot q)/g,\\[0pt]
q\longmapsto v=hT^\top q,\qquad h_Y(q)&=h_X(v)/h+c\cdot q .
\end{aligned}
```

Thus any graph approximating $`h_Y`$ on $`\mathcal B_p(B)`$ to absolute error $`\epsilon`$ gives the guarantee for $`h_X`$ on $`\mathcal B_M(\lfloor B/(gA)\rfloor)`$ with error $`\epsilon/g`$. Starting with $`h_X`$ on $`\mathcal B_M(B)`$ gives $`h_Y`$ on $`\mathcal B_p(\lfloor B/(hC)\rfloor)`$ with error $`\epsilon/h`$. Equivalently, to transport the [host test](host.md#finite-scalar-consequence) to $Y$, radius $`gAR`$ and error $`\epsilon\lt gH/2`$ suffice. Convex additions pull back and rescale by the same positive scalar. The formulas apply to the output after subtraction, with no claim about the error of either summand separately.

Each identity holds on **each** paired reading up to the displayed translation. The exact winner set pulls back in both directions, including ties and all cover realizations. An approximate value alone gives no such implication. The price maps compose to $gh$ times the identity on original prices. On the larger price space the other composite divided by $gh$ is $`L^\top T^\top`$, a projection. The discrepancy from the identity is invisible on differences of codewords. For a further recoding, row-norm bounds and scalar multipliers multiply in composition. Clearing only after composition, or choosing another left inverse, may be cheaper.

In particular the unnormalized moved counts have $`T=4I`$, $`L=I/4`$. Here $g=4$, $h=1$. The original integer radius on raw counts suffices and the error divides by four on return to normalized units.

**Accounting.** A sparse substitution uses one coefficient occurrence per nonzero matrix entry and up to $p$ more for a translation correction. It adds affine gates and wires only. Its maximum depth counted in maxima is zero. With fan-in two, parallel sums take logarithmic arithmetic depth in the largest row length. For either cleared matrix with $e$ nonzeros and row norm $D$, the list takes $`O(e\log(2+p+M+D))`$ bits plus the multiplier and any translation data. An integer input of radius $B$ gives partial sums bounded by $DB$. A rational translation involves its own numerator and denominator bits, including a common denominator if sums are formed that way. The product of printed denominators always suffices for clearing, with bit length at most their total bit length plus one. Polynomial description length does not bound the magnitude by a polynomial. Real coefficients without a description promise give no bit-time consequence.

The invertible case, norm accounting and uniform shrink test are already in [the earlier grid note](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/prices.md) at `e41236918e928dd1d37430b05f5ba4a96bcc04c3`. The following tests distinguish exact exposure, value complexity and the number of physical marks.

## Even one tied face can need an exponential radius

Take any adjacent bit pair $x,y$ in the measurement graph, with its XOR. On those three marks use prices $`(1,-1,-1)`$, zero elsewhere. The exposed assignments are exactly $`(x,y)\in\{(0,0),(1,0),(1,1)\}`$ with **every other bit free**. All score zero. The excluded pattern scores $-2$.

Multiply just the $x$ singleton reading by $`(Q+1)/Q`$, $`Q\ge1`$ integral. Real price distortion is at most two in both directions. **The least integer radius exposing this same face is exactly $`Q+1`$**, even allowing every available auxiliary mark.

To prove necessity, all scores on the face must agree. For any measured pair involving an outside bit we can vary both of its endpoints freely inside the face, fixing all remaining bits suitably. For a pair meeting $x$ take $y=0$, and for one meeting $y$ take $x=1$. The alternating sum of those four scores is minus twice the price of that XOR, as the graph is simple. Thus every such price vanishes. Varying an outside bit now kills its singleton price too. With remaining integer prices $`(a,b,c')`$, equality of the three scores and strict loss on the fourth force

```math
\frac{Q+1}{Q}a=-b=-c'=u>0,\qquad
u=(Q+1)(u-a).
```

Since $u-a$ is a positive integer, $`u\ge Q+1`$. Prices $`(Q,-Q-1,-Q-1)`$ attain the bound. Even a different price for this single face cannot evade the denominator. With an irrational positive multiplier the same equations preclude any integral exposing direction.

Now take $`Q=2^n`$. In [the value theorem](tube.md#statement) the diagonal inverse gives $`A=1`$, $`p=M`$, $`V\le M+1`$ at the zero center and $`\delta=0`$. Thus a polynomial radius retains the leading scalar and positive lift bounds at unit error, even though the indicated radius-one tie is absent from that entire box for sufficiently large $n$. This obstruction concerns exposed configurations. It does not say a circuit is required to output a tied pair.

## A long subdivision of exactly the same marks

Fix an integer $`l\ge1`$. Order the old vertices globally. On each ordered tetrahedron use the model $`0\le x_1\le x_2\le x_3\le l`$ with its ordered vertices running from $`(0,0,0)`$ to $`(l,l,l)`$. Use the unit cubical grid subdivided into simplices by ordering the fractional parts. On every unit simplex each comparison of consecutive coordinates has a fixed weak sign, by integer parts and then fractional order. Thus the model is a union of whole simplices. Setting an extreme coordinate to an endpoint or equating two consecutive coordinates induces precisely the lower-dimensional ordered construction. Thus faces glue by the common vertex order. Each unit simplex has volume $1/6$, giving $`l^3`$ tetrahedra per original. Each grid vertex meets at most eight cubes per old tetrahedron and each cube has six simplices. The original uniform star bound therefore remains bounded independently of $l$.

Every edge becomes $l$ consecutive edges. The same disjoint marked loops have length multiplied by $l$. The underlying base, covers and marked paths up to reparametrization are unchanged. Transport on successive segments composes to the old permutation. No new choice of cover or individual open-segment trace occurs. Writing the subdivision of an original mesh with $T_0$ tetrahedra costs $`\Theta(T_0l^3)`$ tetrahedra and $`O(Ml)`$ mark edges, with logarithmic index lengths. The ordered local simplices and their indexed face identifications can be listed in polynomial time in that output size. The labels of the original marks suffice to keep their prices unchanged.

**One terminal price per whole mark.** Both maps are the identity, distortion one, with the same box and error. The scalar function on every input is identical, so the minimum number of maxima stays identical. At balanced size $`T_0=\Theta(n^2)`$ the lower scale $`n^2\log n`$ becomes, for a refined mesh of $`T_l=T_0l^3`$ tetrahedra, order $`(T_l/l^3)\log n`$ in these units. In particular at fixed $n$ the mesh can grow without increasing the scalar cost.

**A change in what can be priced.** As a recoding, take $l$ entries per mark. A whole loop based at any of the first $l$ subvertices along a chosen old edge has the same moved count by conjugacy. Store weighted copies of this reading. These observations overlap on the same mark. The number of disjoint marks stays fixed. With $`y_{ij}=\alpha_j x_i`$, where $`x_i`$ is now the normalized reading of mark $i$, the induced old price is $`v_i=\sum_j\alpha_j q_{ij}`$. Put $`\sigma=\sum_j|\alpha_j|>0`$. The real forward norm from new to old is $`\sigma`$. The least possible inverse norm is $`1/\sigma`$, attained by $`q_{ij}=\mathrm{sgn}(\alpha_j)w_i/\sigma`$. The triangle inequality gives necessity for an exact price on each reading. There are no hidden linear relations between marks, by alternating differences on every measured pair and then varying each single.

For an integral substitution at score multiplier $g$, the minimum row norm is the minimum of $`\lVert u\rVert_\infty`$ over integer $`u\in\mathbb Z^l`$ with $`\sum_j\alpha_j u_j=g`$, if such a vector exists. Test the unit price of one mark for necessity and use the same vector for every mark for sufficiency. This prices reconstruction of all scores. It need not price an approximation of a scalar optimum.

| Weights | Integral substitution for old price $w_i$ | Radius needed for old radius $R$ | Return from new box $B$ to an old evaluator |
|---|---|---|---|
| $1$ | Put $w_i$ on the first copy | $R$ | Sum the prices, radius $lB$, no rescaling |
| $1/l$ | Put $w_i$ on every copy | $R$ | Sum the prices, radius $lB$, divide the result and error by $l$ |
| $`1/l^2`$ | Put $`lw_i`$ on every copy | $lR$ | Sum the prices, radius $lB$, divide the result and error by $`l^2`$ |

All three substitutions have $g=1$ and preserve exact ties. The last two inverse norms are optimal at $g=1$. Each change costs at most $`O(Ml)`$ affine wiring and $`O(\log(2+l))`$ coefficient bits per entry, in addition to indices. The common-price restriction is particularly useful when $l$ grows, because it returns to just $M$ coordinates before counting.

**Rational shrink.** For one copy $`Y=X/Q`$, transport the old box of radius $R$ by $`q=Qw`$ at unchanged error, or use $`v=q`$ in an old evaluator and divide the result and error by $Q$. Yet for any fixed tested integer radius $B$, choosing $`Q>MB`$ makes $`|h_Y(q)|\le MB/Q<1`$ there. The zero graph passes at unit error. With $`1/l^2`$ copies the same collapse occurs for $`l>MB`$. In both cases the original terminal answers are recovered exactly at transported prices. This is why even perfect recovery of those answers without pricing the transport cannot imply a fixed-box scalar bound.

## Sharp error test on a four-cycle

Give the four edge indicators of a bipartite four-cycle the same copy weights $`\alpha_j`$ as above. There are two perfect matchings with complementary pairs of edges. Write $r(q),s(q)$ for their two linear scores. On the integer price box of radius $B$ the **minimum uniform error of an affine answer** is exactly $`B\sigma`$.

For the upper bound take $`(r(q)+s(q))/2+B\sigma`$. Its error is at most $`B\sigma`$ because $`|r(q)-s(q)|/2`$ ranges from zero to at most $`2B\sigma`$. For the lower bound put each price on the first matching at $`B\,\mathrm{sgn}(\alpha_j)`$ and those on the second at the opposite. This price and its negative both give support $`2B\sigma`$, while zero gives zero. An affine output has vanishing second difference, so its three errors must cover $`4B\sigma`$ with total absolute coefficient weight four. The required number of binary maxima is exactly zero when $`\epsilon\ge B\sigma`$, and exactly one otherwise since one maximum returns the exact answer. Biases are allowed.

Thus the change in scale can destroy a scalar cost even after optimizing over all signed graphs. In the $`1/l^2`$ row of the table, preserving unit error on a fixed integer box costs no maximum when $`l\ge B`$. The matching still has both winners tied at zero. This is a sharp single-factor comparison with the [earlier radius-six control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md#matching-comparison) at `2051c77f6f7277d7c20c4052f120c6f5c7f22209`.

## Checks and limits

[Lean](Tie.lean) verifies the integer obstruction from the three equalities and strict loss, and the affine second-difference lower bound. These two declarations use `propext`, `Classical.choice` and `Quot.sound`. Replay with the [same environment](host.md#adverse-test-and-coverage), replacing `Price.lean` by `Tie.lean`. The elimination of auxiliary prices, the mesh argument and the full transfer are hand proofs.

Run `python3 -B checks.py` here. [Exact checks](checks.py) compare the induced triangulation on every face of the ordered model through five choices of $l$ totaling 1,161 tetrahedra. They test 177 isolating differences on the four- and six-row host graphs, the first eleven integer tie thresholds, 19,683 signed matching inputs and forward and inverse copy prices through $`l=1009`$. They use no generated cover or optimizer for the general host.

A free change of observations need not supply even an approximate common affine decoder at controlled distortion. The results do not charge subdivisions, repeated readings, recovering all witnesses or implementing a particular lift to every scalar representation. A size lower bound phrased solely in terms of the number of refined cells would require a further premise linking those cells to new priced information.
