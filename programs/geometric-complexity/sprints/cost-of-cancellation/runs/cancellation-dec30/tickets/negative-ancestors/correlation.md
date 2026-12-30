# Deep proper ancestors that change sign on a prescribed correlation wall

**UNIFORM · signed · author candidate.** This bound is for the original correlation target. Write $`D_j=j(j+1)/2`$ and $`D=D_n`$. Use [physical comparisons and post-maximum influences](product.md) on a finite acyclic graph of $`G\ge1`$ binary maxima and arbitrary signed real affine operations, biases, fan-out and bypass. Require exact scalar $`h_{C_n}`$ for all real prices. One may minimize size first or use any redesign within budget.

## Claim and quantifiers

Fix two distinct binary words, their edge $e$ and the equality hyperplane $W$ of their scores. Fix the nonzero price $`w_*`$ below **before** seeing the graph. It exposes a face containing $e$. Choose any neighborhood of $`w_*`$ and either open halfspace of $W$. Choose **any one compatible fractional mask per price** in that half-neighborhood. The selection may depend on the entire graph and price, with no regularity requirement.

Call a label eligible if all three conditions hold.

1. It has height greater than $H$, counting itself.
2. Its two slots have opposite **strict** orders at two prices in the neighborhood where the winners are **exactly** the two specified words. Thus it reverses on the open wall of $e$. These two comparisons also persist on perturbing to opposite sides, selecting one endpoint at each price.
3. It has a **proper descendant** at least $d$ further maxima down a path, with negative influence under the selected mask at some price in the prescribed half-neighborhood. Here $`d\ge1`$. These negative probes need not have either endpoint winning.

Put

```math
 \ell=\left\lceil\log_2((n+1)(2G+1))\right\rceil,\qquad
 N=n-2-H\ell,\qquad t=d\ell+\left\lceil\log_{3/2}(2G+1)\right\rceil,
 \qquad M(t)=256t\lceil\log_2(8t)\rceil .
```

For integer $`H\ge0`$ and $`N\ge t`$, the **rank** $k$ of the eligible comparison rows satisfies

```math
 k\gt D_N-N-16N M(t). \qquad (7)
```

Use raw price coordinates and one formal symbol per earlier hinge in the original collected graph, ignoring constants, padding earlier rows with zeros. The count of distinct original maxima is at least $k$. With polynomial budget, $`H=o(n/\log n)`$ and $`1\le d=o(n/\log^2 n)`$ this gives $D-o(D)$ eligible maxima. One can take $`H=\lfloor n/(3\ell)\rfloor`$ and still get $`\Omega(D)`$ with the same range of $d$. With the additional [adaptive report premise](#an-optional-longer-distance) one can take **both** $H$ and $d$ of order $`n/\log n`$ for $`\Omega(D)`$.

Thus for any proposed span of rank at most the right side of (7) there is a price on the prescribed side where **every** resolution has a negative descendant at the required distance from a reversing high label outside that span. Otherwise choose an avoiding resolution at each price. The count ranges across prices. Neither the two reversing prices nor the negative probe need be simultaneous for all labels. This statement is stronger in localization than counting the gates feeding a formal negative expression. It does not turn the count into a bound above $`D\log D`$.

## Project the edge to one apex

Use the [exposed join](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. To recall the map, recode the two words as $(1,0,a),(0,1,c)$ by flips and permutations. If originally they differ in only one bit, first XOR each other bit with that bit. This is affine on the display since the product of two recoded other bits is $`x_i x_j+x_k-x_i x_k-x_j x_k`$ for the distinguished $k$. These operations are invertible there and affine translations of vertices change the scalar by a free linear term.

For words $(s,u,z)$ take $`w_*`$ to be the pullback of the score $`-su-s\,d_H(z,a)-u\,d_H(z,c)`$, where $`d_H`$ is Hamming distance. The winners are the two endpoints and $(0,0,z)$ for every $z$. Map their displayed points to $(s+u,p(z)-s p(a)-u p(c))$, where $p$ lists singles and pairs. Their image is the pyramid

```math
 Y_j=\mathrm{conv}\big(\{(1,0)\}\cup(\{0\}\times C_j)\big),\qquad
 h_{Y_j}(r,v)=\max(r,h_{C_j}(v)),\qquad j=n-2.
```

The directional graph at $`w_*`$ on transposed map directions computes this support. These directions keep endpoint scores equal. More generally when projecting an exposed face use [the restriction rule](core.md#a-restriction-rule-for-all-compatible-fractions). Keep all tied gates other than removable zero sources, even if the output is already affine on a sector. All influences on surviving labels are preserved for induced compatible masks.

## Remove shallow labels while retaining the apex

Here is a version of the [square restriction](../uniform-cost/cones.md#conditioning-the-square-on-a-surviving-word) that works with the extra price. At order $`j\gt\ell`$, write the base bits as $x$ of length $`j-\ell`$ and an $`\ell`$-bit integer $y$. Use the apex price $`s^2`$ and the nonconstant coefficients of

```math
 -(s+a\cdot x-y)^2
```

on the base, reducing bit squares. Choose $s$ and each entry of $a$ on the integer grid from zero through $2G$. Because $`s+a\cdot x\lt 2^\ell`$, every retained word extends to exactly one winner with score $`s^2`$. The apex ties all of them. Project to the apex coordinate and retained singles and pairs. The image of the exposed face is $`Y_{j-\ell}`$.

A first comparison with any nonzero coefficient in the retained coordinates evaluates to a nonzero polynomial of degree at most two. The $`s^2`$ monomial occurs only at the apex, $`a_i^2`$ only at retained single $i$ and $`a_i a_j`$ only at its retained pair. The other coefficients may involve $`s a_i`$ or lower degrees. The grid zero fraction is at most $2/(2G+1)$ by the polynomial root bound, so a common choice avoids zeros for all such first comparisons. The others are strict or zero after restricting the differential, and tied zero sources can be removed. This loses at least one layer in the sense of the [path argument](core.md#a-restriction-rule-for-all-compatible-fractions). It uses a new grid at each step.

After $H$ steps obtain a homogeneous graph on $`Y_N`$ with at most $G$ labels, all of original height greater than $H$. Define

```math
 U_j=\{(r,v):r\gt h_{C_j}(v)\}.
```

Every price in $`U_N`$ lifts by sufficiently small positive perturbations in reverse order to the open wall of $e$ in the prescribed neighborhood. Indeed the apex stays uniquely winning in each pyramid, and at the last step it has precisely the two endpoint preimages. The earlier strict losers remain excluded. All surviving strict orders persist.

At **every** price of the final pyramid, including outside $`U_N`$, do the same lifting of comparison signs to $W$. Perturb an arbitrarily small further amount into the prescribed half-neighborhood, preserving all the strict orders at the lifted point. The mask selected at this actual price respects all those orders and is compatible at the lifted point. At newly strict labels from ties we may take those same fractions at the tie. Its induced mask in the pyramid graph has exactly the same post-maximum coefficients on surviving labels. Fix one such mask per pyramid price. Consequently every label negative at some selected pyramid test is negative at some actual test on the prescribed side. One could start with a selection on a dense subset of the half-neighborhood.

## Pad only ancestors of realized negative labels

Let $S$ be the union of labels negative at any of these pyramid tests and all their ancestors in this graph, using nonzero collected edges. This is an order ideal. Use [partial padding](../uniform-cost/sensitivities.md#proof-by-partial-padding) at `4448b49025b64b90868e8493df51e546f64e0346`, with $S$ in place of the low prefix. It gives

```math
 Y_N+Q=R,\qquad \mathrm{xc}(R)\le2G,\qquad
 h_Q=\sum_{i\in S} q_i r_i , \qquad (8)
```

where $`r_i`$ here denotes the hinge output, not the apex price. For clarity, on the complement take zero offsets and use backward bounds $`N_i=|c_i|+\sum_{j\gt i}|A_{ji}|N_j`$. On $S$ call that right side $`L_i`$ and take $`q_i=1+L_i`$, $`N_i=1+2L_i`$. The inequalities $`0\le t_i\le q_i+c_i+\sum_{j\gt i}A_{ji}t_j`$ with the original linear projection and readout translation define $R$ after projection. They give bounded feasible coordinates. On the complement the induced mask realizes $`t_i=s_i\lambda_i`$ with nonnegative widths. On $S$ all widths are strictly positive so one can extend backwards to tight support at the same test. The [gap identity](core.md#the-terminal-obstruction) bounds every feasible value. With just $S$ and offsets $`q_i`$ the same identity gives $Q$ separately. This proves (8) without requiring any one mask across different prices.

## Restrict the negative support on the apex cone

Only for computing $`h_Q`$ on $`\overline U_N`$, replace all comparison labels in $S$ that do not take both strict orders on $`U_N`$ by a fixed slot valid throughout. Continuity covers the boundary, including comparisons tied on open sets. Do this by affine substitution. This is a **local** simplification of the readout of $Q$. We keep (8) as a global identity and do not assert that the simplified graph works elsewhere.

Measure distance downstream in the graph **before** this local deletion. Among the remaining labels let $A$ consist of those reaching a selected negative label at distance at least $d$. These are all eligible by lifting, including the path length and strict reversals. They form an order ideal in the simplified graph, because an edge there comes from a path before deletion. Outside $A$ the graph has depth at most $d$ after treating $A$ as available. In fact a path with $d+1$ remaining labels has a first label reaching a negative one at distance at least $d$, since even the last lies in $S$. The terminal negative label may have been deleted locally.

The raw base-price rows of the comparisons of $A$ after all these operations have rank at most $k$. Every transposed price substitution and every affine elimination acts simultaneously on the formal coordinates of (1) in [the product proof](product.md). A retained hinge keeps its own symbol. Eliminated hinges are replaced by linear combinations or zero in the directional graph. Projecting to just raw base coefficients then cannot increase rank. This argument does not charge the derivatives as separate maxima.

Suppose $`k\le D_N-N-16N M(t)`$. In the common kernel of these base rows impose zero on the $N$ singles. The resulting price space has dimension at least $16N M(t)$. Apply [internal and cross sums](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md#internal-and-cross-sums) at `3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3` with the pair coordinate evaluations on that space. These span its dual since singles vanish. The cited input yields $t$ disjoint groups whose internal and cross sums are all independent there. Identify the bits of each group, setting unused bits to zero. This is an exposed face of $`C_N`$ by penalizing squared disagreements and unused ones, with maximum zero. The price map on this face takes group internal sums to single coefficients and cross sums to pair coefficients. It is onto on the kernel, hence has a linear right inverse $I$ into it. The harmless factor two on diagonal bilinear sums is invertible.

Take the exposing price with apex price zero. Differentiate the whole identity (8) there and project by the transpose of $`(r,v)\mapsto(r,Iv)`$. This replaces $`Y_N`$ by $`Y_t`$. For each summand we use its entire exposed face and the same projection. The positive lift cost cannot increase, since restricting its inverse image to a maximizing equation and projecting suffice. On $`\overline U_t`$ the perturbations stay in $`\overline U_N`$ for sufficiently small positive steps. This follows from exact piecewise linearity and the definition of the projected pyramid. Thus one may differentiate the simplified negative graph on these directions.

For the comparisons of $A$ the derivative of the raw part now depends only on $r$. By induction the same holds for their hinge derivatives, and each is linear in $r$ on $`r\ge0`$. This includes a tie taking the positive part of a multiple of $r$. The condition $`r\ge0`$ holds throughout the closed apex cone because zero belongs to $`C_t`$. Replace these outputs by their linear expressions there. What remains on the cone has depth at most $d$.

## Recover the whole base from one slice

Apply the square step $d$ more times, now to the graph computing the negative support **only on the closed apex cone**. At each step expose the same faces on the global identity and project. Again closed apex directions stay in the previous cone for sufficiently small steps. The linear substitutions and differentiation on the restricted graph are valid there. The degree-two avoidance is for its first layer and uses only its current size bound. After these steps the pyramid has order $`m=t-d\ell`$, and its current negative support is linear on $`\overline U_m`$.

Write the final pair as $`Y_m+Q'=R'`$. A linear support on that full-dimensional cone has a common maximizing point $`q=(q_0,q_b)\in Q'`$ there. Take any optimizer in the interior, compare to the linear formula in both directions, then use continuity. The slice of $R'$ at apex coordinate $`q_0`$ is exactly $`\{q_0\}\times(q_b+C_m)`$. Inclusion of the translated base is immediate. If $`(q_0,q_b+x)\in R'`$, evaluate at $`(h_{C_m}(v),v)`$ for every $v$. Subtracting the value of $q$ gives $`v\cdot x\le h_{C_m}(v)`$, hence $`x\in C_m`$. The slice costs only an equation. This contradicts [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)) since $`(3/2)^m\ge2G+1`$. Their symmetric display and the singles and pairs display are linearly isomorphic. This proves (7).

[Slice.lean](Slice.lean) verifies the support inequality deduction given separation and translated inclusion, and the square score with its equality condition. The graph, geometry, rank and asymptotics use the mathematical proofs and cited inputs.

## An optional longer distance

Conditional on the [one-round face lemma](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-022116-adaptive.md#keeping-the-whole-answer-fixed-with-bounded-distortion) at `5dbbe68680efa03ba51008bd35fc20411e34b33c`, one also has

```math
 24\sqrt{k}\gt N-t . \qquad (9)
```

Indeed otherwise apply that lemma to the span of the simplified raw base rows of $A$, identifying singles and pairs with symmetric matrix entries. The dimension is at most $k$. Obtain a face and a linear map annihilating the span and mapping the face onto $`C_j`$ for $`j\ge t`$. Choose the apex price equal to the base optimum at its exposing price. Use the transpose of this map for the base directions as above. The closed cone argument, $d$ square steps and the terminal slice apply unchanged. Taking $`H=d=\lfloor n/(4\ell)\rfloor`$ gives $`k=\Omega(D)`$ under polynomial budgets. The reviewed two-batch result alone is not invoked for (9).

## Limits of the transfer

The [previous wall theorem](../merged-fan/reversals.md) already counts many simultaneous reversals between a **single pair** of wall prices, including ones feeding a negative expression. The [earlier uniform bound](../uniform-cost/sensitivities.md) already places negative influence above a height cutoff on many cones. Here the priced labels reverse on a specified true wall and are **proper ancestors at prescribed distance of actually negative gates** under any per-price selection. The tests can differ by label. Fixed geometry and arbitrary masks matter. Requiring negativity when the two endpoints themselves are the only winners is stronger. For example in the supplied graph $`\max(h_{C_n},w\cdot p(a),w\cdot p(b))`$ implemented by two extra binary maxima for the endpoint words $a,b$, one can select the endpoint on their entire winning region. All old influences then vanish. Global deletion removes those redundant maxima.

A graph approximating the target to bounded absolute error on all real prices has an exact homogeneous limit by scaling and dropping biases. The same formal rows and paths apply. For any prescribed direction, at sufficiently large radii all nonzero limiting comparisons keep their signs. Thus strict reversals transfer along sufficiently distant rays, and any actual mask induces a compatible limiting one. The half-neighborhood assertion for biases uses directions and arbitrarily large radii in this version, without a fixed finite radius or an assertion about exact output winners of the approximation. The exact theorem itself permits biases without passing to a limit.
