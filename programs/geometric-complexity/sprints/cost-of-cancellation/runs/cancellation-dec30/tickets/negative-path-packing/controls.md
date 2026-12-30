# What shared paths and signed weights can conceal

**Author controls for the signed obligation.** All examples count physical maxima in a supplied graph. The first is an exact matching projection. It tests the proposed implication from one activation to disjoint paths, even if independent middle signals and nonzero transmissions to each negative slot are added as hypotheses. The final calculation concerns a change of expressions that preserves an already supplied scalar function.

## Two dependent paths

Use raw prices $`u_1,\ldots,u_h`$, $`x_1,\ldots,x_k`$, $`y_1,\ldots,y_l`$ and $`z_1,\ldots,z_t`$, with $`h,k,l\ge 1`$. Use two more prices $A,B$. Write $Q$ for the sum of the positive parts of **all** the raw prices except $A,B$. Test the support
```math
 \max(A,B,Q).
```
It is the join of two endpoints and the unit box in $D=h+k+l+t$ coordinates. Take the common center zero and the true wall $`A=B\gt Q`$.

First set $t=2$. In addition to $Q$, compute
```math
\begin{aligned}
 P_0&=0,& P_i&=\max(P_{i-1},u_i),\\[0pt]
 W_j&=(P_h+x_j)_+,& R_0&=\sum_j W_j,\\[0pt]
 R_i&=\max(R_{i-1},y_i),&
 V_a&=(R_l+z_a)_+,\qquad L_a=\max(R_l,-z_a).
\end{aligned}
```
Output $`\max(A,B,Q+\sum_a(L_a+z_a-V_a))`$ with the outer maxima in that order. The correction is zero at every price. Keep separate physical occurrences as displayed. In particular no choice at a tie changes the support or the exposed face.

At any price with $`A=B\lt Q`$, $`u_1\gt0`$, all later $`u_i\lt0`$, all $`x_j\gt0`$, $`y_i\lt0`$, $`z_a\gt0`$, every compatible mask gives exactly two negative influences, both $-1$, at $`V_1,V_2`$. The positive influences at $`L_a`$ cancel them on $`R_l`$ and all earlier shared maxima have zero influence. The terminal slot differences each have nonzero **total** coefficient one from every $`W_j`$ post-maximum perturbation. Their rows on these $k$ signals are equal. The $k$ middle differences have independent actual gradients $`e_{u_1}+e_{x_j}`$. Every prefix, middle and suffix comparison reverses on the same true wall. To reverse any one, vary its own fresh coordinate about the other slot, then take the equal endpoint prices sufficiently large. Scale to any neighborhood of zero. All signs used at the probe except the unused endpoint tie persist on a neighborhood on both sides.

One path per terminal uses at most $h+l+4$ labels in union. Each path can take all of the prefix and suffix, only one $`W_j`$ and its own terminal. Both long paths pass through $`R_l`$. The union of **all** paths to the two terminals contains $h+k+l+2$ labels.

## Growing the family

The same formulas for arbitrary $t$ give $t$ negative terminals, $tk$ ancestor incidences just from the middle, $h+k+l+t$ labels in their full ancestor union including terminals, and at most $h+l+2t$ labels on one path per terminal. The graph costs $D+h+k+l+2t+2$ maxima including the $D$ box hinges. At $`h=l=\lceil n/\log n\rceil`$, $`k=n^2`$, $`t=\lceil n/\log^2 n\rceil`$, even the best single path per terminal has union of order $`n/\log n`$. The earlier $D$ box hinges refer to the separate evaluation of $Q$ and never feed a terminal.

In fact **every** base vertex has a probe with the structural and gradient conclusions. Pick nonzero coordinates in its sign orthant avoiding all nontrivial ties in the displayed trunk and tails, then put $`A=B\lt Q`$ and scale. Each new comparison uses its own fresh coordinate. On a full open cell the $k$ middle gradients stay independent by their $x$ coordinates, and each tail pair sends zero net influence to the trunk. At arbitrary exceptional probes there is always a compatible mask choosing corresponding slots in each pair so that this cancellation still holds. Thus invoking a different price with extra ties cannot force disjoint long paths under **every** mask. The nonzero transmission assertion above uses the specified positive middle region.

This support is a linear projection of a bipartite perfect matching polytope. In a directed acyclic graph take parallel alternatives for the two endpoints and a series of binary choices of weight zero or the corresponding raw price for the box. Parallel arcs can be subdivided privately. Put a left copy of each vertex except the sink and a right copy of each except the source. Add the arc edges and a zero diagonal for each internal vertex. A perfect matching traces one source-to-sink path with all unused vertices on their diagonals, since it has no other directed cycle. Every path gives a matching and every optimum is kept, even at ties. This uses no complete matching compilation theorem. Arbitrary redesign is allowed. Dropping the correction gives the same answer with $D+2$ maxima. A raw-row span of at least $D+2$ is necessary, since otherwise all comparisons are constant along a nonzero direction and the support is linear there, impossible for this full-dimensional join. Thus even a constant factor of minimum suffices for the failure of path addition, while a minimum graph here avoids the test altogether.

## A version without a cancelling pair of tails

For the same prefix, middle and suffix, set $`T_a=R_l+z_a`$, $`V_a=(T_a)_+`$ and introduce fresh prices $`b_a`$. Take as base score the sum over $a$ of
```math
 \max(-V_a,\max(2T_a,b_a+V_a))
 =\max(0,2T_a,b_a,b_a+T_a).
```
Check $`T_a\le0`$ and $`T_a\ge0`$ separately. The right side is a sum of choices of supports, monotone in the common support $`R_l`$. It too is a matching projection by the same path construction. For this verification sums use series composition, maxima use parallel composition and a factor two can just double arc weights. Copy subexpressions as needed only in the description of that polytope. Use the displayed **left** formula with shared trunk to count gates, at cost $h+k+l+3t+2$ with the endpoints.

Choose the same positive middle region as before, now with $`z_a`$ giving $`T_a=-2`$ and $`b_a=-1`$, with $`A=B\lt0`$. All base terms have unique winning slope zero. The only negative influences on this open base test are again $-1$ at $`V_a`$ under every mask, and the same path and nonzero transmission calculation applies. The terminal cannot simply be replaced globally by either slot. Replacing it by zero fails at positive $`T_a`$ and sufficiently large $`b_a`$, replacing it by $`T_a`$ fails at the test. Nevertheless the term can be redesigned as $`\max(2V_a,b_a+V_a)`$. The conclusion is about a structural inference from a common activation, with no lower bound on minimum negative multiplicity in this example.

## Why total nonzero path weights are a different requirement

Here is a local algebraic obstruction for a **given** signed graph. Count the same maxima after writing each as its second slot plus $`r_i=(z_i)_+`$. This changes neither the price function nor the original post-maximum coefficients. Let $`M_i`$ bound the absolute post-maximum coefficient over all original masks, finite by compactness. Use any $`K_i\gt 2M_i`$.

At each original label suppress the subscript and consider the following identity using three further physical maxima.
```math
 u=(-r)_+,\qquad v=(z-r)_+,\qquad m=\max(-u,z/2-v),\qquad K(m-r/2)=0 .
```
Both residuals $u,v$ vanish and $m=r/2$. Adding these identities to the scalar leaves **all** values and ties of the original graph intact, at total cost $4G$. This is a comparison of equivalent expressions. It needs an existing graph and supplies no feasibility premise.

At any one price choose original mask $s=1$ for $`z\gt0`$, zero otherwise. Use weight $s$ on the second slot of $m$, and hinge fractions $1-s,s$ at $u,v$ respectively. These are compatible, including at zero. Do this for all labels simultaneously. Then the new coefficients at $u,v,m$ are $-K(1-s),-Ks,K$. The direct increments at $r$ and $z$ are
```math
 K((1-s)^2+s^2-1/2)=K/2,\qquad K(s/2-s^2)=-sK/2 .
```
After propagating through the old fraction the increment at $z$ vanishes. Thus none of the additions for later labels alters the old coefficients at their predecessors. Each old post-maximum coefficient becomes strictly positive. Every negative label is a tied residual with slot difference $s z-r$ at the chosen branch. Its formal response to any earlier post-maximum perturbation other than at its own $r$ is zero, because the response of $r$ to that perturbation is $s$ times the response of $z$. Injection at its own $r$ gives coefficient $-1$. The same cancellation gives zero input gradient. On open sign cells the selected negative residual is persistently tied.

Consequently no test demanding **every** compatible mask in **every** supplied graph can force even two distinct earlier maxima with nonzero total transfer to the slot difference of a negative label under this redesign. This obstruction also applies conditionally to any polynomial graph if one exists, with the polynomial budget adjusted by a constant factor. It does not apply a priori to minimum graphs. The positive theorem takes independent gradients at structural ancestors and actual negative output influence at the terminals. Neither quantity requires nonzero total transfer between them. [Guard.lean](Guard.lean) verifies the local value and coefficient identities. [controls.py](controls.py) tests dependent paths and simultaneous cancellations including zero differences.
