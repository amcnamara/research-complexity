# A common residual product before and after minimizing

Use the [fixed graph and cost](repair.md), [original disagreement](bypass.md) and [interface class](interfaces.md) at $`r=3`$. The three conditional inputs to the lower side are **induced packing, fixed full-alphabet Index lifting and connected rational Tseitin degree** as in [Lift2](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). All orders below are sufficiently large. All orders of NOT gates are topological, and records consist of the actual inputs to those gates. Use no hardwired transcript when choosing a new circuit.

## The same product for both signs

Take $`T=2T_0`$ with $`T_0`$ from [the direct map](../l3-product/product.md#the-map-and-constants), so this is inside [the reviewed range](../l3-projected-budget/budget.md). Use [the path packing proof](../l3-residual-cost/paths.md#attach-one-path-per-retained-piece) at `992f5944f00a80ac3c6e9b817d899dab97179261` to select $`M+1=\Theta(P/\ell)`$ pieces, one path of $`\lceil H_0\ell\rceil+2`$ core vertices per piece where $`H_0\ell`$ bounds the ports of any tested region. All unused incidences including chords are zero. Choose the packing fraction small enough to leave any required constant fraction close to one of the core unused. Keep $M$ locks and one permanently failed free piece by disabling its permissions. Recall [the bypass lists](../l3-residual-cost/paths.md#a-binary-bypass). Each anchor requires $`u+d=1`$ on its tree and request edges. The route copies $d$ to the end by equality. Lock it there to zero, or leave it free.

Every assignment of the independent permissions on the locked pieces gives an actual element of $Z$. No tested region sees a whole path. For $`F_+`$ use $`u=0,d=1`$ with zero data and drop one missing core equation per path to accommodate the far endpoint. For $`F_-`$ a response at the failed free anchor has to carry zero along the whole route by the omitted vertex and zero boundary. This requires $`u=1`$, impossible with the permissions disabled. These arguments also apply with the extra marker below. The true positive answer is the conjunction of the $M$ locked tasks. A solution gives a coherent row, and infeasibility gives the actual fixed-charge negative by [affine summation](bypass.md#which-inputs-disappear-from-the-disagreement). Thus **all comparison inputs**, including the unseen rows and all columns used to certify drops, are still within the original disagreement. The product belongs to $`\mathcal C_3`$ and its successes and failures are covered on both sides by (1). In particular $`Z'`$ misses this entire product.

## One raw repair inside the original disagreement

In this section $Z$ always means the reviewed disagreement, **not** the unrelated cylinder named in [the earlier full-promise repair](repair.md#a-common-exclusion). Choose a spare core vertex $a$ with all neighbors unused, each having only its zero star. This is possible by excluding the used vertices and their neighbors, a constant times the chosen fraction of $P$, with the core of order $`\Theta(P)`$. At $a$ include $`p=1111`$ as well as zero. This extra star cannot be used in a solution. It changes neither sign nor the two status proofs. It defines a common marker across all rows, permission words, pins, and even all placements leaving this neighborhood spare.

Let $J$ consist of the other fourteen nonzero ports at $a$ and the eight ports at each neighbor with a one toward $a$. Put $`E_0=\{x:p\in x,\ J\cap x=\varnothing\}`$. Every marked product above lies inside. Delete $p$ exactly on $`E_0`$ by replacing all uses by

```math
 x_p\land\bigvee_{i\in J} x_i .
 \qquad (4)
```

This costs $`45+1=46`$ binary gates and no NOTs. As in the full repair every coherent row survives and every covering table remains valid. Crucially this substitution **also maps $Z$ into $Z$**. On $`Z\cap E_0`$ the zero star at $a$ must be present. Otherwise $`F_+`$ fails in a region containing $a$ and a neighbor, available in the physical neighborhood list. In any free-boundary test containing $a$ and any neighbor the old hull $`\{0,p\}`$ was already forced to zero. If no neighbor is tested the star can be changed to zero freely. Hence $`F_+`$ remains one. By monotonicity $`F_-`$ stays zero. Using a single unsupported port without the hull argument could lose the required residual promise.

For the actual minimum $`s_k^Z`$ of size before the cap at allowance $k$, let $`s_k^Z(-E)`$ forget both obligations on any $`E\subseteq E_0`$. The image of (4) avoids $`E_0`$, whence

```math
 0\le s_k^Z-s_k^Z(-E)\le46,\qquad
 |\Delta_k^Z-\Delta_k^Z(-E)|\le46,\quad
 \Delta_k^Z=s_k^Z-s_{k+1}^Z .
 \qquad (5)
```

The second bound subtracts two numbers in $`[0,46]`$. Both hold for the full minimum as well. This covers arbitrary gates and redesign. No net exterior reduction of 47 gates is possible from a minimum at the same allowance, even with complete freedom inside the marked set. A move saving $b$ gates elsewhere at allowance $`k+1`$ implies $`\Delta_k^Z\ge b-46`$. Moving to $`k-1`$ gives $`s_{k-1}^Z-s_k^Z\le46-b`$. An exterior construction fits after repair if its size is at most $`P^8-46`$. No such slack is needed to rule out savings above 46 at an actual minimum. The constant diagnoses whether a growing number of gates can be removed while retaining every exterior answer. This reasoning supplies no estimate of the cost of solving that exterior in the first place.

## Order of choices and the midpoint

Fix the marked or unmarked product. Take **any one** correct implementation of size at most $`P^8`$ on this product, including a full or a raw residual separator after physical minimization. Choose **any** topological order of its $k$ actual NOTs. With $`q=2^{32784}`$ keep the original full alphabet. For the middle cut use

```math
 B_{14}=768\lceil\log_2(4P^{14}+2)\rceil,\qquad
 Q=\left\lceil\min(\lambda T/3,(\lambda T-B_{14})/2)\right\rceil=\Theta(\ell).
```

Indeed $`\lambda T\gt2B_8`$ with $`B_8`$ defined using $`P^8`$, so $`\lambda T-B_{14}=\Omega(\ell)`$. Only the auxiliary exclusion uses the larger degree. Now [the checked socket argument](../l3-review-faces/review.md) at `a787a2e65d747394d476c6532ed6a6bf488869fe` applies with these parameters. The [proof](../l3-formula-front/sockets.md) needs linear socket count $S$, $`M=\Omega(P/\ell)`$, $`Q=\Omega(\ell)`$ and the gap above $`B_{14}`$ on the surviving component. All hold. The alternative choice of $T$ changes the constant in $Q$, so the stronger estimate $`Q\gt\lambda T/4`$ is unnecessary here.

In detail, sample one coherent logical row independently in each lock. Low at a socket enables just its sampled tuple, high enables all its tuples. For a face pinning at most $`C=\lfloor\delta P\rfloor`$ of these switches, process blocks with fewer than $Q$ touched sockets, lowering their free switches one block per step. Expose only the sampled labels outside the large components before the steps. At each eligible step the component has inclusive middle boundary at least $`\lambda T-2r_i\gt B_{14}`$ if $`r_i`$ sockets are pinned there. The internal top is below the before word. A coherent internal row supplies the after word and an internal column forces a failed lock by odd marginals, even with all alternate tuples at high pins. The fixed free failure puts each of these words in $Z$. The frozen guard at the maximum column transcript has at most $`P^8`$ monotone gates. The checked translation and OR bound therefore gives conditional probability at most $`P^{-4}`$ of missing the strict drop. This is for the same physical circuit, irrespective of how many later uses each producer has.

For $`H_C=\sum_{i=0}^C\binom Si2^i`$, take $`\delta\gt0`$ fixed sufficiently small as in [the simultaneous count](../l3-formula-front/sockets.md#paying-for-adaptation). There is **one** row choice such that **every** allowed face has at least

```math
 m=M-\lfloor C/Q\rfloor-\left\lfloor\frac{\log_2 H_C}{3\ell}\right\rfloor
   =\Omega(P/\ell)
 \qquad (6)
```

strict decreases. Use the initial word and the endpoints of any $m$ strict decreases on that face. These $`m+1`$ words are distinct. This statement comes **after** the choice of implementation and order, including all effects of minimizing. It does not put the same rows on two implementations.

For any $`j\le k`$ take the indicator of membership in the $`w_j`$ observed patterns of the first $j$ bits on these endpoints, or on any $j$ selected positions. For the [score test](../../../../CONTROL.md) the selected mean $`\alpha=1`$ and the uniform mean $`W=w_j/2^j`$ give

```math
 2^k\ge\alpha(m+1)/W=(m+1)2^j/w_j . \qquad (7)
```

* At $`j=\lceil L/2\rceil`$ a bounded $`w_j`$ would give $`\Omega(P/\sqrt{\ell})`$ and hence the lower midpoint. At $`j=\lceil L\rceil`$ it would give the rival lower endpoint. For arbitrary producers a minimum with $`k\le\ell-L/2+O(1)`$ gives only $`w_j\ge\Omega(2^j/\sqrt{\ell})`$ from this reasoning. Any gain beyond the baseline needs a real deficit in the observed fraction or another improvement of the score.
* For a **minimum on the restricted obligations**, allow all $U$ and all $`V\cap\mathcal C_3`$, or intersect both with $Z$. Also consider just the product. At the fixed allowance $`k'_0`$ of (3) the optimum size is at most $`O(P^7)`$ before the cap. Taking any exact physical minimum, $`k\le k'_0=\ell-L+O(1)`$ even if it uses fewer NOTs. Thus (7) forces $`w_j=\Omega(2^j)`$ on **every** good face and every set of positions. More strongly, for any nonnegative score whatsoever and any sequence of distinct words in that circuit, $`\alpha(m+1)/W\le2^k=O(P/\ell)`$ for positive uniform mean $W$, simply by comparing its sum with the whole cube. This last assertion survives a different choice of rows, schedule or word subset. The same ceiling holds if the allowed count increases by any fixed constant.
* Consequently the first missing implication for the full adversarial proposal is an **exterior consequence** of minimizing on the actual $Z$ or the full closures. A proof universal for minima on just these restricted promises, however many placements are tested jointly, would contradict (3). Conversely a minimum on all $Z$ need not be a minimum on this smaller class. Equation (5) concerns the other direction of deletion, retaining the exterior. It cannot be used to infer that the product alone pins down global cost.

These are fixed-degree statements, with no saving-dependent choice of exponent or subsequence. They do not settle the two unrestricted midpoints.
