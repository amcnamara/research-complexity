# A true pair with few possible payers on any prescribed small tree

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author countertest.** Fix a prefix tree of register masks **before** making the presentation. From any supplied real pair, one can make a true pair on which every possible negative dual at every prescribed start uses only direct price inequalities along a prescribed branch. This holds at all endpoints, through arbitrary choices of preimages, translations and splits. The cost is the original cost up to a constant plus $`O(D+mJ)`$ for $J$ distinct nonroot mask nodes. On the adaptive mixed test of [DESIGN](../pr-design/adaptive.md) at `42d91187e36a`, **every one of these prescribed starts is exceptional at every sibling end**. Both conclusions survive the specified paid padding.

Thus the implication from *an arbitrary menu fixed in advance* to the desired capped selection on that menu can fail even with the old negative body fully present. This statement is a transformation of any input pair. It does not supply an input of benchmark width. The tester in the sprint can choose the path after seeing the transformation and can start switches off that path.

## 1. Cost and quantifiers

Fix the register dimensions and payload order from [the brief](../../../../SPRINT.md). Take a nonempty family of full paths. Include all their prefixes and count distinct stage and mask nodes, including their histories, in $J$. There are $f$ full paths and $`U=(m+1)J`$ price nodes including the closing steps. Freeze only this tree and the order. Start with any nonempty real $Q$, $`R=Q+C_n`$ and lifts of widths $a,b$, allowing all the original equations, affine projections and unbounded fibers. Use $`\lambda=n^9`$. The new pair has total width at most

```math
                a+2b+6D+3U+f+2.                                     \qquad (29)
```

There are two levels of confinement.

* All starts in the tree together use only $U$ positions, for **every** choice of admissible successive prices in the resulting experiment, dual or terminal witness.
* On any one prescribed path all of its starts use only its $`t(m+1)`$ positions. This bound applies to switches starting on that path even if the end leaves lie outside the prescribed tree.

Here and below the positions count **negative** inequalities. There is no restriction on how the positive test selects payers. We keep the actual positive lift, translations and all crossings for the resulting pair.

For $`J=O(n\log n)`$, (29) is $`O(a+b)`$ by the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. In particular this stays below the polynomial cutoff eventually on any hypothetical sequence of benchmark size. Use (29) for larger inputs, where the transformed pair could exceed the cutoff. For any graph restricted to these starts the cut with $`X=[I]`$ and $H$ the $U$ positions has **zero** excluded raw payments. With the sprint quotas this gives

```math
                 \Phi\le BU=O(BD\log D)=o(IL)
                 \qquad\big(B=o(n/\log^3 n)\big).                  \qquad (30)
```

This applies before or after resplitting and without a threshold. One path alone gives the sharper $`Bt(m+1)`$ bound. The claim covers any use of the prescribed starts, including designating positive sources by some other rule. In the unrestricted graph a marked position might be discovered using an entirely different start. The bound also does not apply to interval reselection off the tree, except when the **positions** are already restricted by the on-tree samples.

## 2. A common addition from the tree

First choose provisional cumulative prices $`u_s`$ at all $U$ nodes. At a new step take its elementary reading with coefficient one and a sufficiently large positive weight on the preceding price, enforcing successive minima on $`Q,R,C_n`$. Index every price by its full prefix and step, so that common histories use the same choices. With $`P_0=Q+\lambda R`$, each leaf $V$ admits a common optimizer $`p_V`$ in $`P_0`$ throughout that branch. This follows from simultaneous lexicographic optimization on both summands. No assumption is made about a common optimizer across branches.

Use [REGISTER's directions](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4`. Let $`l_h,b_h`$ be the weight-one and weight-two register bits, and $E$ with subscripts denote unit coordinate vectors. Define

```math
 \begin{aligned}
 g_{hi}&=E_{b_h}/2+E_{x_i,l_h},\\[0pt]
 z_V&=M^{-1}\left(\sum_{h,i} V_{hi}g_{hi}
                     -\tfrac12\sum_{i,j}E_{x_i,y_j}\right),\qquad M=d+1,\\[0pt]
 Z&=\{z\in[-2,2]^D:u_s\cdot z\ge0\text{ at all provisional nodes }s\}.
 \end{aligned}                                                       \qquad (31)
```

The scale $M$ keeps even the summed weight-two coordinates strictly inside the cube. The element used here is the entire polytope $Z$. The points $`z_V`$ witness specific contacts.

Write $`T_A=\sum_{i\in A}x_i-u_h`$ with $`u_h`$ here the register value, $`F_j=T_A(T_A+1)/2-T_Ay_j`$, $`G=T_A^2`$ as in [the switch calculation](cut.md). On $`g_{hi}`$ these score $`1/2-A_i`$ and $`2-2A_i`$ at this stage and zero elsewhere. The common shift in (31) contributes $`|A|/2`$ to the unscaled payload score and zero to the closing score. Thus

```math
             M F_j(A)\cdot z_V=\tfrac12 |A\triangle V_h|,
             \qquad M G(A)\cdot z_V=2|V_h\setminus A|.
```

All cumulative scores are nonnegative. Each stage begins with a payload step. Hence $`u_s\cdot z_V=0`$ exactly on the branch of $V$, with strict positivity at every other node. The polytope $Z$ has interior, for example at a point with a small positive value on each $`E_{l_h,y_j}`$ and zero elsewhere. This gives positive payload readings, zero closing readings and strictly positive cumulative readings.

The successive elementary minima on $Z$ along $V$ include $`z_V`$. To see this inductively, the preceding provisional price is zero on the previous successive optimum, and the next provisional inequality therefore gives a nonnegative elementary reading on that face. The value at $`z_V`$ is zero. The provisional cumulative price by itself need not impose all preceding equalities on $Z$. The actual weights in the final experiment are free to be larger. Any weights implementing successive minima give the same successive face.

Now set

```math
                 P=P_0+Z,\qquad P+C_n=(1+\lambda)R+Z.              \qquad (32)
```

Equivalently add $`Z/(1+\lambda)`$ to both bodies before the stipulated padding. Present the positive side by its scaled product of cost $`b+2D+U`$. The ordinary product for $P$ costs $`a+b+2D+U`$. It includes the entire old loss. The next step **redesigns** its presentation. Simply choosing a split into the new terms of a product would not exclude the old terms after reselection.

## 3. Which direct inequalities suffice?

Let $`q_V=p_V+z_V`$ and $`K=\mathrm{conv}\{q_V:V\text{ prescribed}\}`$. Every actual cumulative price along the branch of $V$ wins at $`q_V`$, since successive minimization on a sum keeps the corresponding sum of successive minimizing faces. The point can depend on the branch. Give each provisional price one direct inequality on the output,

```math
                u_s\cdot x\ge \min_{P_0}u_s .                      \qquad (33)
```

These inequalities are valid on $P$ because $`\min_Z u_s=0`$. At $`q_V`$ only the branch inequalities are tight, by the strict scores off that branch.

Every facet of $P$ meeting $K$ is implied by (33). Indeed a minimizing facet price $w$ meeting the hull wins at some $`q_V`$. Thus it wins separately at $`p_V`$ on $`P_0`$ and $`z_V`$ on $Z$. At $`z_V`$ the cube constraints are strict and all off-branch provisional constraints are strict. LP duality on (31) writes $w$ as a nonnegative combination of the branch prices. Each summand wins at $`p_V`$ on $`P_0`$. The same combination of the right sides in (33) therefore equals $`w\cdot q_V`$. This last equality is essential for preserving the old body.

For all remaining facets choose $`\epsilon\gt0`$ so small that

```math
            P^+=\mathrm{conv}\big(P\cup(K+\epsilon[-1,1]^D)\big)
```

still satisfies them. Their finite list has strictly positive margins on compact $K$. Use [the convex hull construction](reserve.md#sufficiency) at `ad741bb0515dc70bffd16200c2a55e0a8d76ffed`, including the simplex of $f$ weights for $K$. The block costs at most $`a+b+2D+U+f+2D+2`$. At zero homogenizing weight, lift recession directions project to zero even with unbounded fibers. Convert universally tight rows into equations. Intersect the block with the $U$ direct inequalities (33) at the same output. The result contains $P$ and imposes every facet, proving equality at **all** real prices and the count (29).

At each $`q_V`$ there exists a preimage strict on the entire $`P^+`$ block. Indeed the output is interior by the added cube. Average one witness strict on each remaining block row and give the average a sufficiently small positive weight in a representation of $`q_V`$, lifting the other point in that representation as well. Keep (33) at the resulting output. For any actual branch price the zero gap at this one preimage makes every optimal dual vanish throughout the block, including every row inherited there. Strictness on all off-branch direct rows kills those too. This argument constrains the start multiplier independent of the end, including if an alternative end gives very large old slack.

## 4. The adaptive exception is exact

Use any of DESIGN's sibling endpoints $V'$ at a prescribed start with path mask $A$ and current payload $j$. Write $v$ for its sibling mask. At (33) for that very node, the mixed slack differences at $V'$ are

```math
                       D_{p,s}=-\lambda(A-v).
```

The direct row reads only the output, so each component preimage gives the same answer. The old term stays fixed across the four components. All previous register counts match and the earlier steps at this stage do not read the new payload. The provisional price has coefficient one on that payload step. This proves the identity even when actual and provisional cumulative weights differ. If $`A\ne v`$, this position has positive average slack by nonnegativity. Its span alone makes $A$ exceptional at that end, both for DESIGN and for [the stronger exception test](adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531`. No positive multiplier at that particular position is needed for the exception test.

There is no probability conflict. The probability of visiting even one prescribed first mask is at most $`J(2/3)^d`$ under the prescribed law. For polynomial $J$ this is exponentially small. For the unrestricted adaptive choice one needs a different operation. The perturbed outer test in [the earlier example](box.md) covered more starts but failed a true price. Equation (32) has exact equality everywhere. No upper bound on the cost of the original pair is supplied by this construction.

## 5. Checks and comparisons

The proof uses the ordinary convex hull formulation in [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1) as in [the contact criterion](reserve.md). The new step is choosing the common addition to control the entire cone of prices at each of several anchors. The earlier [JOINT transfer](../pr-joint/transfer.md) at `ee30f34b4f48ea8266a663ccea319ed43674c795` allows supplied multipliers on sampled tests. Here every optimal multiplier is covered for the indicated starts. These scopes have different timing and different menus. The same [prior search limitations](reserve.md) apply. No priority claim.

[Tree.lean](Tree.lean) verifies the bit scores, the cumulative zero test, the conical inequality and simultaneous exclusion at a strict witness. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](tree.py) checks 24,576 prefix evaluations and a two-anchor polygon at 168 directions. The face arguments, true pair transformation, cost and scope remain hand proofs without independent review.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/tree.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tree.lean")
node graph/github_math.cjs "$d/tree.md"
```
