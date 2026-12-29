# Repeated restrictions can remove a large shared space

Use [the fixed comparison](projection.md) and one prescribed active piece. We give a positive test for forced permissions with **no bound on dimensions shared across cuts**. The test can work even when the full aggregate allows every permission to change. We give a precise sufficient condition, a failure example, and a stronger case giving a full local decision in both modes. All tests are designed before the layouts. The reduction takes place on the images of the blocks, independently of how the old choices are named.

## Opening the permissions

Work over the binary field. Use the local affine hull of the raw list at every star. Each hull bit is a positive function of 16 ports, computed by a constant size truth table. Use free boundary and require that no enabled tuple has a one toward the exterior, so pinned and free agree. Distinguish the following locations.

* The fixed part has prescribed local homogeneous spaces. Require that the hulls there are exactly one complete coset each. Use the full-coset and competing-hit tests of [the projection construction](projection.md#fixed-part-and-arbitrary-lists).
* Each of $m$ known permission vertices is required to have a nonempty list and just one value of its three other incidences. In the opened problem free its permission incidence. In the true problem the remaining 1 or 2 entries already form their own affine hull.
* The other vertices form disjoint blocks $i$ of at most $s\le\ell/8$ vertices each. Enumerate all assignments from the hulls with agreement internal to the block. Sum their edge discrepancies as in (1), projecting away the fixed homogeneous contribution. Write $X_i$ for the set of images so obtained, each hit an OR of positive assignment flags.

Use $E$ for the quotient by the fixed homogeneous image, of dimension $O(P)$. In $E$ the opened problem is precisely

```math
 t=Ap+\sum_i x_i,\qquad x_i\in X_i,\quad p\in\mathbb F_2^m . \qquad (10)
```

Here $t$ uses the fixed coset shifts and the fixed three-bit projections at permissions. The permission bit itself is absolute, with zero as its reference. This equivalence follows by solving for the fixed part after all other choices. Require that $A$ is injective and set $S=\mathrm{im} A$. These are fixed properties. Supply in advance, at each block, any finite collection of subspaces $C_{i,\lambda}$ of the image of the local discrepancy map. An intended installation has $X_i-X_i$ contained in **one** such space at each block, independently of the other choices. It need never identify that space to the circuit.

## Reduction and guard

Start with $X_i^0=X_i$ and $D_i^0=\sum_\lambda C_{i,\lambda}$. At each step require that $X_i^r$ is nonempty and meets just one coset of $D_i^r$. Let $q_i$ be a predetermined representative of that coset. It need not be attained. Compute

```math
\begin{aligned}
 O_i^r &= S+\sum_{j\ne i}D_j^r,\\[0pt]
 X_i^{r+1} &= \left\{x\in X_i^r:
     t+x+\sum_{j\ne i}q_j\in O_i^r\right\},\\[0pt]
 D_i^{r+1} &= \sum_\lambda
    (C_{i,\lambda}\cap D_i^r\cap O_i^r).
\end{aligned} \qquad (11)
```

Only the $X$ and reference data depend on the input. The spaces decrease, hence stabilize in $O(P)$ steps by the initial sum of dimensions, at most four per vertex summed over blocks. At stabilization stop even if further trimming of lists might help.

1. At valid stages **every** solution of (10) survives. Substitute that solution in the middle line of (11). Each other contribution differs from its representative in the corresponding space.
2. On intended layouts with an opened solution all the requirements hold. Subtract two surviving elements in one block. The difference belongs to $O_i^r$ by the middle line, to $D_i^r$ by the current requirement, and to the same original choice $C_{i,\lambda}$ by containment. This proves the next requirement using survival for nonemptiness.

At any stage with $D=\sum_iD_i^r$ satisfying $S\cap D=0$, impose the last requirement

```math
 t+\sum_i q_i\in S+D .
```

Project this sum along $D$ onto $S$ and then invert $A$. This gives a single vector $p_\star$ necessary for **every** opened solution, even on malformed inputs passing the guards. Indeed (10) agrees with this prescription modulo $D$. Let $J$ require that all permissions actually supply their indicated ports. If $J=0$ the true local problem has no solution. An intended upper with a true row gives $J=1$. For an intended moving negative obtained by deleting a needed permission from such an upper, all opened data are unchanged and $J=0$. For the entire fixed permutation $J=1$.

**Stronger case.** If all $D_i^r=0$ the retained lists each have just one image. The final membership test then also certifies existence in (10). Thus on guarded inputs $J=1$ implies a local assignment in the hulls respecting the zero boundary. More generally the same holds when each retained list fills its entire indicated coset, tested by requiring some complete coset as well as forbidding competing hits. This stronger guard need not hold on all intended installations in the nonzero case.

## Physical gates and global uses

As in (2), conjoin the presence tests into $a$, including the final membership bit, and put all competing hits and boundary violations into $b$. For a unique hit the OR of all the other hits supplies its opposite. In each stage use these paired signs to compute the $q_i$ and the membership tests in (11). Intersect the results with the old hit flags by AND. This inductively gives exactly the required lists conditional on all previous guards. If a guard ever fails then $a=0$ or $b=1$, regardless of the behavior of later gates. Linear operations on paired bits have constant cost per binary addition. Switch requirements in $J$ select the raw ports positively using the paired projections and $p_\star$. No absence test on an unpaired raw bit is used.

Each block has at most $`2^{4s}\le\sqrt P`$ possible images. An OR or AND over an empty set has its usual constant value. Even filling all cosets within the local image uses only this many positions per block. Only cosets meeting the local image need representatives, which can be chosen in that image. Extracting all representatives takes at most $O(P^3)$ gates per round. Compute $t+\sum_iq_i$ once. For block $i$ adjust by $q_i$ and apply a fixed linear map with kernel $O_i^r$, costing $O(P^2)$ gates. Compare the result to each precomputed image of a candidate $x$ at cost $O(P)$ each. Thus the price per round is $O(P^3)$ and the total joint positive price is $O(P^4)$ per proposed piece. Space operations independent of the input are nonuniform choices of wires and constants.

* The positive bit $b\lor(a\land J)$ changes on every selected moving deletion and is constant on all intended fixed permutations. Replacing $J_f$ by $J$ in (3) preserves **all** positives. At $O(P/\ell)$ proposals the refined reviewed pair still costs $`\ell-L+O(1)`$ NOTs and $O(P^5)$ physical gates. The new pass rules out the indicated moving negatives inside the old residual.
* In the stronger case use $J_0=J_f=J$ in [the timed scalar](timed.md), with the indicated stronger guards. A local **hull** assignment suffices when combined with the exterior certificate because all covering equations are affine. The price increases by at most $O(P^4\log P)$, within $O(P^5)$. This scalar stays constant even if active nonswitch data, ranks and shifts vary within the same interval along its tested positives, provided the guards and local certificates continue to hold and the counted exterior remains fixed. Full sufficiency, (6) and the linear global height remain as before.
* In the stronger case [the two parity substitutions](masks.md) apply as written. The slope sum proof uses only that the local assignment meets the hulls. For the **necessary** test alone use the modification below. Both versions preserve the height estimate (8) with size $3s_W+O(g(P^4+m_W))$ for a supplied positive vector of size $s_W$ and length $m_W$. The price in (9) changes by at most $O(P^4\log P)$, with all its transfer implications intact.

For the modification, in the active piece enlarge **only** the permission lists, by adjoining every present tuple with the permission bit flipped. This is monotone. For the two substitutions do so in the indicated parity at all indices through the current one, still requiring all indices at least two back to be at top. Use $J$ in place of $J_0$. On phase three the selected substitution is exactly this enlargement on the active piece. On all fixed switch steps it is constant even though the true lists vary.

To justify preservation of $V$, a global hull assignment after enlargement must have permissions $p_\star$ by (10) and (11). All those tuples were already supplied since $J=1$. It would give a hull assignment before enlargement, impossible on a negative. Conversely absence of a global hull assignment implies membership in $V$. Sum a selection of local affine equations giving a contradiction in global edge variables, with $0=1$ available for any empty list. This gives equal slopes on both ends of each edge and right sides of odd total. Offset adjustment on the connected host gives the exact singleton charge as in [the installation](../l3-observation-height/installation.md#on-the-actual-tuple-vertices). Thus enlargement preserves negatives as needed. A true positive is preserved by inclusion. Phase two still excludes every positive. This version need not hide a change **outside** the permission lists.

## When the restrictions suffice

Write $\pi$ for projection modulo $S$. Suppose every choice of one space at each block satisfies $`S\cap\sum_i C_{i,\lambda_i}=0`$ and, separately at each block $i$, all its options have the same image $B_i$ under $\pi$. Smaller subchoices including inactivity are allowed by containment. Then **one round suffices** for the necessary test, even with arbitrarily large shared images.

Indeed lifts in any option are unique. Take a vector in $`B_i\cap\sum_{j\ne i}B_j`$ and fix one decomposition by the other blocks, lifting in any of their options. Adding any lift in block $i$ lands in $S$ and in a permitted sum, hence gives zero. So all lifts at $i$ agree on this intersection. Each summand of $D_i^1$ projects into the intersection since $\pi D_j^0=B_j$. Thus all of $D_i^1$ lies in **every** option at $i$. Sum over blocks and apply the hypothesis to one transversal.

The number of rounds can grow without a common projected image. In a basis $s,b_0,\ldots,b_{n-1}$ take $S=\langle s\rangle$. Block zero offers the line of $b_0$ or of $b_0+s$. Block $i\gt0$ offers the line of $b_i$ or of $b_i+b_{i-1}$. Choices are triangular modulo $S$. Initially $D_i^0$ is the span of both options. At each round the last surviving block loses both options because no other surviving block supplies its leading bit. Every earlier block keeps both since the next span supplies its leading bit and the preceding span or $S$ supplies its other bit. Hence $n$ rounds are needed to eliminate the intersection with $S$.

There is a genuine limit to (11). In a basis $s,x,y$ take $S=\langle s\rangle$. Offer the lines of $x,y$ in one block and the lines of $x,x+y+s$ in the other. Every transversal avoids $S$, even the dependent pair with two copies of $x$. Both aggregate images modulo $S$ are already full, so (11) never reduces either space and their sum contains $s$. This only obstructs the stated sufficient condition. Merging the two blocks makes a direct list test cheap here.

[Reduced.lean](Reduced.lean) checks cancellation between surviving choices, the common-lift step and uniqueness after separation. [reduced.py](reduced.py) checks 16,384 translated cases. With arbitrary sublists there are 2,304 safe predictions, including 512 without existence, and 1,296 fallbacks. It also checks 1,022 triangular choices and finds 24 stalled cases among 240 two-block menus avoiding the permission in every transversal. The induction, positive gates and applications are hand proofs.
