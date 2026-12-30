# One pair reverses many deep ancestors on every prescribed wall

**Author candidate for signed work.** Consider the [prescribed-star join](common.md#an-exposed-join-through-the-specified-words) with $`m=n-q-1=\Omega(n)`$ competing bits. Use its fixed $`w_0`$ and its $`2^q`$ endpoint words. Assume exact local support as there, now allowing $`1\le G\le n^p`$ for any fixed $p$. This test gives fewer simultaneous reversals but imposes a path requirement on **each one**. Put

```math
 g=\lceil\log_2(2(n+1)(G+1))\rceil,\qquad
 d=\left\lfloor\frac{m}{20g}\right\rfloor .
```

Choose a center vertex of $E$ and a neighborhood of $`w_0`$. At each price there where the center outprices all other vertices of $E$, choose any compatible split of each comparison, with one shared fraction in $`[0,1]`$ at a tie. Outside ties use the winning slot. Influence is the coefficient in the scalar output after injecting a unit just after a physical maximum and propagating through these choices, including all signed paths.

For sufficiently large $n$, a **single set of at least $d$ distinct original maxima** reverses strictly on one pair of central prices exposing $E$, hence on all the paired walls and triangle routes in [the first theorem](common.md). In addition, every one of these maxima

* has at least $d$ earlier maxima in path order, and
* has a path through at least $d$ further maxima to a proper descendant with **negative influence** under the selected splits at some price on the prescribed side in the neighborhood.

Here $`d=\Omega_p(n/\log n)`$ when the competing fraction is fixed. The pair and set may depend on the split selection. The negative probes and descendants may vary by label, and the center need only beat the other endpoint words at those probes. The signs on the two central prices are simultaneous. Neither disjoint paths nor rank $d$ is assumed or concluded.

The [one-wall ancestor result](../negative-ancestors/correlation.md) at `843d0341ae2f8f07409ac326cd3ef5f4eb6196c0` controls a larger rank with potentially separate reversing pairs. We use its square restriction, influence transfer and partial padding below. The change is to keep a **finite list of shallow graphs**, then give each several independent chances to lose each layer. This avoids paying the logarithm of the list length at every depth. The comparison estimate at the end uses [Alon's biclique bound](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2).

## First restrict the original graph

Collect the affine operations, writing each binary maximum as its second input plus a hinge in the first minus the second. A nonzero coefficient of an earlier hinge gives an actual path. In every restriction a collected edge lifts to an old path, since a nonzero sum of path weights has a nonzero term.

Take the derivative at $`w_0`$ in join prices $`(0,v,-r)`$, and add $r$ to its output. It computes the support $`\max(r,h_{C_m}(v))`$ of

```math
 Y_m=\mathrm{conv}\big(\{(1,0)\}\cup(\{0\}\times C_m)\big).
```

Its open apex region $`U_m=\{(r,v):r\gt h_{C_m}(v)\}`$ lifts to prices exposing exactly $E$. At every price of the pyramid all endpoint scores lift equal, whether or not they win.

Here is one square restriction from $`Y_j`$ to $`Y_{j-5g}`$. Use $`5g`$ bits as a binary integer $y$ and retain the remaining bits $x$. Choose $s$ and all entries of $a$ independently and uniformly in $`\{0,\ldots,2^{4g}-1\}`$. Give the apex price $`s^2`$ and the base the score

```math
 s^2-(s+a\cdot x-y)^2 .
```

This score has zero constant. Every $x$ has exactly one tied extension since $`s+a\cdot x\lt2^{5g}`$. The face projects onto the smaller pyramid by keeping the apex coordinate and the retained singles and pairs. Differentiate in the transposed projection directions.

For a homogeneous graph of at most $G$ comparisons a first-layer gap with nonzero projection to these retained prices evaluates to a nonzero polynomial of degree at most two. Indeed $`s^2`$, $`a_i^2`$ and $`a_i a_j`$ occur uniquely at the apex, retained single and retained pair, respectively. The chance of vanishing is at most $`2/2^{4g}`$ by the polynomial grid bound. A first-layer gap with zero projection is either strict or has identically zero directional gap and can be eliminated too. Thus except with probability at most $`2G/2^{4g}\le2^{-3g}`$ every first comparison disappears. This lowers the maximum depth by at least one if it is positive. Even a failed trial cannot increase depth.

Apply $d$ successful restrictions to the graph computing the pyramid support, choosing any successful square each time. Write $`N=m-5gd`$. Every retained comparison now has original height at least $`d+1`$, counting itself. Indeed a lifted path can be extended at its start by a predecessor at every successful step. Bypass wires are permitted. All strict comparisons on $`U_N`$ lift to their original labels at prices exposing exactly $E$, by successively taking small steps backwards. At a square the apex has only the earlier apex as preimage. At the original join the apex has the whole endpoint part as preimage.

For any price of $`Y_N`$, including outside the apex region, lift it in the same way. Then perturb slightly to make the center strictly best among endpoint words, preserving all strict comparisons at the lifted price. Use the selected fractions at that probe. They remain compatible at the unperturbed lift and induce compatible fractions on the final graph. Post-maximum influences of retained labels are unchanged. Strict eliminated gates propagate their fixed slots. A removed tied first-layer gap has no incoming hinge, so its fractional choice cannot affect the coefficient of a retained label. This is the [restriction rule](../negative-ancestors/core.md#a-restriction-rule-for-all-compatible-fractions). Do not delete arbitrary tied interior gates. Fix one induced mask per pyramid price.

## Only the ancestors of actually negative labels are needed

Write the resulting homogeneous graph in price $u$ as

```math
 z_i=v_i\cdot u+\sum_{j\lt i}A_{ij}h_j,\quad h_i=\max(0,z_i),\qquad
 F=v_0\cdot u+\sum_i c_i h_i .
```

Let $S$ contain all labels having negative influence somewhere under the induced masks and all their ancestors. Use the [partial padding identity](../uniform-cost/sensitivities.md#proof-by-partial-padding) at `4448b49025b64b90868e8493df51e546f64e0346` to get

```math
 Y_N+Q=R,\qquad \mathrm{xc}(R)\le 2G,\qquad h_Q=\sum_{i\in S}q_i h_i . \qquad (5)
```

Here $`\mathrm{xc}`$ counts real lift inequalities, allowing free equations. To verify (5), in reverse order set $`L_i=|c_i|+\sum_{j\gt i}|A_{ji}|N_j`$. Take $`q_i=1+L_i`$ on $S$ and zero elsewhere, and $`N_i=q_i+L_i`$. Project

```math
 0\le t_i\le q_i+c_i+\sum_{j\gt i} A_{ji}t_j
 \quad\text{by}\quad v_0+\sum_i t_i v_i .
```

Every feasible vector is bounded by the $`N_i`$. Its price evaluation is at most $`F+\sum q_i h_i`$, by bounding $`t_i z_i`$ by the upper endpoint times $`h_i`$ and cancelling the cross terms. For equality choose the induced fraction of the upper endpoint backwards. Outside $S$ all successors are outside, so the upper endpoints are exactly the original nonnegative influences by reverse differentiation. On $S$ the upper endpoints are strictly positive by construction. This realizes the bound at every price. Setting $`v_0=0`$ and all $`c_i=0`$ with the same offsets realizes $Q$ by the same calculation. The construction is a proof of a lift bound for this given graph. No test queries are charged as additional graph copies.

## Resolving a list instead of forcing all ancestors to vanish

Within $S$ let $A$ be the labels with a path of length at least $d$ to some selected negative label, counting edges between maxima. It is closed under taking predecessors. Use generic prices in $`U_N`$ to list the $M$ actual ternary records **on $A$ alone**. The proof of [strict incompatibility](common.md#counting-signs-over-one-flat-face) applies on this open set because the recorded subgraph contains its own predecessors. Zero slots remain free.

Resolve each record once, substituting the resulting linear functions into the expression for $`h_Q`$. This gives $M$ globally defined homogeneous graphs, each of size at most $G$ and depth at most $d$. A path of $`d+1`$ remaining labels would start at a member of $A$ because its last label is still an ancestor of a negative label or itself negative. At every point of $`\overline U_N`$ **some** graph on this list equals $`h_Q`$. This follows on generic points by substitution and on the closure by finiteness and continuity. No ordering between the list values is required.

Apply $`2d`$ more independent square trials. At every trial take the entire exposed faces of both summands and of $R$ in (5) and project. This preserves (5) with the smaller pyramid and with the same positive lift budget, by imposing one maximizing equation before projection. Differentiate **all** list graphs on the same trial. They still give a pointwise cover of the projected negative support on the new closed apex region. In fact a direction in that region keeps the previous apex among the winners for all sufficiently small positive steps at the exposing price. Along this ray the old negative support and every list graph are affine for sufficiently small steps. A member agreeing at two distinct steps agrees in slope. Finitely many members suffice even if the agreeing index varies. No derivative of a purported global branch selection is taken.

For each fixed list index the probability of a failed depth drop, given all earlier choices, is at most $`2^{-3g}`$, counting a depth-zero graph as successful. A graph remaining nonlinear needs at least $d$ failures. For any prescribed $d$ trial numbers the conditional bounds multiply by successive conditioning. Hence the chance that **any** index retains positive depth is at most

```math
 M\binom{2d}{d}2^{-3gd}\le M\,2^{-(3g-2)d}.
```

If $`M\lt 2^{gd}`$, this is below one. Fix a realization in which the whole list becomes linear. Put $`l=m-15gd\ge m/4`$ and denote the final projected identity by $`Y_l+Q'=R'`$.

## Intersecting the translated slices

On the closed apex region the support of $`Q'`$ now equals one of at most $M$ linear forms pointwise. There are points $`q_1,\ldots,q_b\in Q'`$, $`b\le M`$, meeting every winning face there. To see this, take a generic open apex price with unique negative winner, avoiding the equality hyperplanes between any vertex form and any different list form. The winning vertex must itself be a list coefficient. These vertices cover the closure by density and finiteness. An arbitrary inactive list coefficient need not belong to $`Q'`$.

We have

```math
 C_l=\bigcap_{i=1}^b\{x:(0,x)+q_i\in R'\}.
```

Inclusion follows by addition. For any base price $v$, test $`(h_{C_l}(v),v)`$ on the boundary of the apex region and choose a tight $`q_i`$ there. The corresponding slice implies $`v\cdot x\le h_{C_l}(v)`$. Separation proves the reverse inclusion. A lift can share $x$ and use independent auxiliary variables for the $b$ slices. Thus by [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3),

```math
 (3/2)^l\le\mathrm{xc}(C_l)\le 2GM .
```

The symmetric matrix display is linearly isomorphic to the singles and pairs display. Since $`l\ge m/4`$, $`gd\le m/20`$ and $`\log_2(2G)=o(m)`$, this contradicts $`M\lt 2^{gd}`$ for large $n$. Therefore $`M\ge2^{gd}`$.

Let $k$ be the largest number of opposing strict signs on one pair of these records. The complete biclique cover gives

```math
 2^{gd}\le M\le\sum_{i=0}^k 2^i\binom Gi\le(1+2G)^k\le2^{gk}.
```

For the middle bound one may expand the identity matrix using the polynomial $`\prod_{i=1}^k(1-s/i)`$ of the number $s$ of opposing positions. Each squarefree monomial on $i$ coordinates has rank at most $`2^i`$ by listing their orientations. The next inequality encodes the oriented subset in sorted order with blank padding. Hence $`k\ge d`$ as asserted. Lift this single pair to the original graph, then move it across all the endpoint walls while preserving its strict signs. The ancestor paths and negative probes are already attached to the original labels and need no replication. Under bounded absolute error on all prices the claim holds for the homogeneous graph. At large enough dilations of the probes each original compatible mask induces a limiting compatible mask, so one can select the masks after choosing a dilation preserving the strict signs at each probe. No finite radius uniform in the graph is asserted.

## A long path still need not be paid per wall

Here is a stronger version of [the projected matching control](routes.md#a-nonzero-route-to-the-pivot). Use $m$ jobs in this paragraph, independent of the correlation parameter. Add prices $`z_j`$ and $`b_j`$ for $`1\le j\le m`$. Compute

```math
 H=\max_j z_j,\quad u_i=p_i+iH,\quad
 V=\max(B(u),b_1,\ldots,b_m),\quad
 V'=\max(B'(u,c),b_1,\ldots,b_m).
```

Use a chain for $H$ and independent chains beginning at each matching value for $`V,V'`$. These are tractable supports. All coefficients multiplying $H$ in the assignment objectives are positive, so each such objective takes a common maximizing choice of the auxiliary price. With the endpoint score $R$, mark guard $C$ and prices $`r,t,t'`$ of the linked control, compute

```math
 \max(r,0,C,R,t+V,t'+V')=
 \max\big(r,C,R+\max(0,-R+V-V'),t+V,t'+V'\big).
```

Indeed $`V'\ge V`$, with equality when $`C\le0`$. This is the guard calculation with the center as the protected alternative. Set $`z_1=0`$ and the other $z$ prices negative, all $b$ prices negative, and reuse the permutation tests, losing offsets and negative marks. At $`R=0`$ the new hinge is the common edge pivot. Decrease $R$ slightly by changing the endpoint offset. Then the center wins uniquely and the terminal maximum of $`V'`$ has influence **minus one** under every compatible split. One such probe works for all marked sorter IDs. The marked branch is globally essential by the independent price $`t'`$.

Every marked comparator has a collected edge from the last gate of the $H$ chain and into the first gate of the $`V'`$ chain. Indeed on collecting with the second slot as baseline, the linear parts of high and low route the two wires by a permutation. The incoming difference sees two distinct coefficients of $H$. Each hinge symbol reaches two output positions with opposite signs and distinct rank weights, so it has nonzero coefficient in $`B'`$. The intermediate symbols are treated as separate coordinates in this calculation. After freezing actual strict choices the same conclusion holds by the two-wire calculation in the linked control. The two long chains persist under collection. On the sample prices all their propagating slots win strictly. The total cost remains $`\Theta(m\log m)`$, with $`\Omega(m\log m)`$ common reversals, each with $`m-1`$ earlier and $m$ later maxima along paths. The same chains are reused even on a **single** wall. A depth times incidence argument still lacks disjointness. The control gives an order-optimal implementation, without a requirement that every redesign preserve this wiring.

## Coverage

[Residual.lean](Residual.lean) proves the two-sample slope inference from a finite menu, the intersection inference given tightness and separation, and the final dimension inequality. Its three axiom lists use subsets of `propext`, `Classical.choice` and `Quot.sound`. Use the [Lean command](common.md#scope-and-checks) with `Residual.lean`. [The replay](deep.py), run as `python3 -B deep.py` alongside `routes.py`, tests the marked coefficients after affine collection, the negative probe and 52,488 guard cases, 108 square extensions, 240 polynomial rows and the retry arithmetic. The physical graph restrictions, probability argument and asymptotics are human proofs. The lift bound uses the cited theorem. No independent verdict or literature priority is claimed.
