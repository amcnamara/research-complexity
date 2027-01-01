# What the supplied descriptions cost

**Author audit of [A–C](../../../../TRANSFER.md)** at `7c990686a1fd97d7e9d01037c810354f34c901fd`. All three claims hold under the stated conventions. The real minima in fact satisfy $`M(C)=V(C)`$ by an earlier bounded-extension argument. The rational audit below concerns only the printed cap and reverse accounting. Neither conclusion improves the asymptotic lower bound.

Fix a nonempty compact convex polytope $`C\subseteq\mathbb R^D`$. Write $R=U(A)$ and $Q=W(B)$ for the nonempty images. Use one pair before all parameters, with equality of bodies (hence equality of support values for every signed real direction, with all ties retained). Count both lists of inequalities. Equations are free and coefficients real. In $V$ the fibers can be unbounded. In $M$ both lifts are bounded and $`d=\dim B`$ is the dimension in its own affine hull.

## A. Sign and equivalence

For the Euler calculation, partition a bounded polyhedral set into relatively open cells that are relative interiors of polytopes. Under an affine map such a cell of dimension $e$ has relatively open image of some dimension $j$. Indeed the map on affine hulls is open, and a segment from the image of a relative interior point through any other relative interior target extends past that target. Interpolating on the source gives a relative interior preimage. Each fiber over the open image is a nonempty relatively open bounded polyhedron in dimension $`e-j`$, of weight $`(-1)^{e-j}`$. The integrated weight is $`(-1)^e`$. Refining overlapping images and adding signed cell contributions gives the required Euler Fubini rule, including for compositions. Only finite polyhedral subdivisions are needed for this identity. No size bound on a subdivision enters the price.

Closed nonempty fibers of $A$ have weight one by compact convexity. On $`\mathrm{relint}(B)`$ the preceding calculation with $`q=\dim Q`$ gives weight $`(-1)^{d-q}`$ on $`\mathrm{relint}(Q)`$ and zero elsewhere. Thus with convolution under addition and $I$ denoting an indicator,

```math
 (-1)^d\chi_c(F_z)=(I_R\star L_Q)(z),\qquad
 L_Q=(-1)^q I_{-\mathrm{relint}(Q)}.
```

Check the inverse on displacement $t$. At zero the weight of $`\mathrm{relint}(Q)`$ cancels the sign. Outside the direction space of $Q$ there is no fiber. Otherwise, for nonzero $t$, on any line parallel to $t$ meeting the relative interior, write the closed chord as $`[\alpha,\beta]`$ in the coordinate with step $t$ equal to one. Requiring $`v\in\mathrm{relint}(Q)`$ and $`v+t\in Q`$ leaves $`(\alpha,\beta-1]`$ or the empty set. Both have weight zero, also at equality of the endpoints. Slice and add to obtain $`I_Q\star L_Q=I_{\{0\}}`$. This includes a point $Q$.

Convolving by $`I_Q`$ proves necessity of $R=C+Q$, since a closed decomposition fiber is empty or compact convex. Conversely convolve $`I_R=I_C\star I_Q`$ by $`L_Q`$. This is the polyhedral inversion in [Pukhlikov–Khovanskii, Theorem 2, p. 343](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7) (1992, English 1993). Their Corollary 2 on p. 344 concerns generation of virtual polytopes. Neither classification nor a sheaf theorem is needed here. The reflection matters, and the prefactor uses the **lift** dimension. Forgetting a hidden interval leaves $q$ fixed while changing both the raw sign and $d$.

## B. Historical inequality and bit ledger

The reverse direction keeps the closed descriptions by A, so $`V(C)\le M(C)`$. On either side of a supplied virtual pair, use the notation of B with $r$ inequalities.

* The slack image of the affine equation space is an affine space. Its intersection with $`s\ge0`$ is exactly the feasible slack image. A difference in a fiber of the slack map satisfies all homogeneous equations and has zero change in each inequality. Through any feasible point the entire line in that direction is feasible. Boundedness of the nonempty visible image kills the linear part of the output on every such direction. Hence the output factors affinely through the slacks, even with a free kernel. For $r=0$ the image is one point and free equations suffice.
* In $`s\ge0,\ Es=f`$ take a preimage of each visible vertex with as few positive entries as possible. Such a preimage exists because the possible counts form a nonempty finite set. A dependence of the positive columns would allow both small perturbations along a null vector. Extremality forces their images to coincide with the given vertex. The output change in that direction therefore vanishes. Moving in one of the two senses until the first positive entry vanishes contradicts minimality. This argument includes a singleton image and avoids assuming that the initial unbounded lift has vertices.
* For reals a bound on the sums of these finitely many witnesses retains the image by convexity. Nonnegativity then bounds every coordinate. The historical inequality cap costs one row per side at most, so $`M(C)\le V(C)+2`$.

**Bit audit on supplied explicit rational data.** Let $N$ count the full encoding including dimensions, equations, projection and constants, with explicit arrays. In the affine elimination of B the starting linear relations on inputs, slacks and outputs have dimensions $`O(N)`$. Clearing denominators by their product costs $`O(N)`$ bits per entry at this stage. For a $k$-row square minor of entries bounded by $2^L$ in absolute value, the determinant has $`O(1+kL+k\log(k+1))`$ bits by the permutation expansion bound. Pivot bases, affine solutions, and elimination coefficients have polynomial bit lengths by ratios of these minors. Reduced rational elimination has polynomially many operations with polynomial intermediate bits (pivoted Schur entries are bordered minor ratios). Forming the slack equations and the factored affine output takes a fixed number of such stages with polynomially many entries. Clearing the resulting equations again still has polynomial total bit cost. No density or bit guarantee follows from the inequality count alone.

Include the right side $f$ in the cleared entry bound $`H\ge1`$. On $k$ positive columns choose a nonsingular $k$-row minor. Its integer determinant has magnitude at least one and each replaced determinant has magnitude at most $`k!H^k`$. The all-zero case needs no minor. For $`1\le r`$ the proposed cap and its binary length satisfy

```math
 \sum_i s_i\le r\,r!\,H^r,\qquad
 \mathrm{bits}(r\,r!\,H^r)=O(1+r\log(r+1)+r\log H).
```

Only the selected witnesses need to fit. The cap need not have polynomial *value*. For instance use $`0\le x\le1`$, $`t\ge0`$, $`u\ge0`$, $`u=2^\ell`$, a free coordinate and output $x$. The four slacks sum to $`1+t+2^\ell`$. Ignoring the right side or bounding the cap by a polynomial in the bit length can discard the entire image.

The printed optional tests for rows tight throughout a bounded lift use at most one rational linear feasibility or slack test per row, covered by [Khachiyan's polynomial LP theorem](https://www.mathnet.ru/eng/dan42319) (1979). The remaining affine rank calculation suffices because averaging strict witnesses gives one point strict on all remaining rows. All associated equations and coefficients count in the encoding. The reverse accounting copies both closed descriptions. These costs are polynomial in the supplied length and imply the stated overhead for already explicitly generated rational families. This audit assumes the description promises and gives no test of the target identity or bit bound for arbitrary reals.

## A prior sharpening for real minima

[Fiorini, Kaibel, Pashkovich and Theis, v2, p. 2](https://arxiv.org/pdf/1111.0444v2#page=2) (9 July 2012, [journal](https://doi.org/10.1016/j.disc.2012.09.015)) already justify bounded extensions at the same inequality cost. See also the [earlier local comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shadow-prior/images.md) at `0d26b9038136206fd0a7f5fbd41d2ffe22635a6a`. In slack space the argument is particularly short. If the lift is unbounded, a nonzero recession direction exists, is nonnegative and is invisible. Its coordinate sum is strictly positive. The same direction takes each chosen witness up to any common level above their sums. The slice at that level is bounded and has unchanged image. It uses a free **equation**. If already bounded, keep the lift as it stands. Applying this existence result on both sides and then A proves $`M(C)=V(C)`$. The slice can change individual faces and the relative dimension. The proof applies A afresh. This is separate from the supplied rational cap audit.

## C. Labeled intersections, including incorrect pairs

Let $J$ be the indices left after removing only inequalities tight everywhere on $B$. For $`I\subseteq J`$ use the common tight face $`B_I`$ (possibly empty), $`B_\varnothing=B`$ and $`T_I=R+(-W(B_I))`$. The missing part of the closed section $`D_z`$ is exactly the union of its sections on the rows in $J$. Indeed simultaneous strictness is equivalent to relative interior by the averaging argument above and the supporting hyperplane property. Every closed intersection is compact convex when present, including the empty-list intersection. Its presence is exactly $`z\in T_I`$. Finite inclusion–exclusion gives

```math
 \chi_c(F_z)=\sum_{I\subseteq J}(-1)^{|I|}I_{T_I}(z).
```

No correctness premise was used. Two copies of a marked row have combined deletion coefficient $`-1-1+1=-1`$ with the other indices fixed. A never-tight row contributes nothing. Making an always-tight row strict would erase the open factor. For a point $B$ there are no nonempty marked faces. A hidden positive-dimensional cube mapping to a point still has marked faces. Confusing these cases loses the sign.

**Verification boundary.** These are hand arguments by the assigned author, with prior exposure to the launch note. No independent verdict, Lean proof of A–C or priority claim is made here. Running `python3 -B programs/geometric-complexity/sprints/cost-of-convolution/controls.py` at the opening revision gave 2,166 planar and 1,125 interval and hidden-cube comparisons. At $`(3/2,3/2)`$ the stated square and diamond give closed weight one, removed weight two and raw answer $-1$ for the incorrect pair, versus $`1,1,0`$ for the genuine sum. These finite tests check conventions only. The [decision model](../../../../../../CONTROL.md) and [sprint](../../../../SPRINT.md) retain their original scope. Individual membership tests and the expanded signed sum are different resources. The open issue is how many original inequalities are forced jointly after redesign.
