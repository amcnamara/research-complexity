# The same segment can require one correction or many

**KERNEL · slack · author check.** Fix the [mixture model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. For its segment, one dictionary forces $`\binom{3r-2}{r-1}^2`$ linearly independent normalized corrections, each with a negative coordinate. A second dictionary works with one nonnegative correction and is smaller for $`r\ge 2`$. Both include the entire continuum, and both widths grow exponentially. This rules out inferring an invariant correction dimension from the optimizer cells of a supplied body alone.

## Model and scope check

For an $r$-mask $A$ on $`k=3r`$ labels let $`j=|A\cap V|`$ and write $`G_A(x)=-u_A(p(x))`$. Substitution gives

```math
 G_A(x)=t(1-s)+(s-t)j+\binom j2
   =\frac{(s+1-t+j-1)(s+1-t+j-2)}2 .
```

Consecutive integer factors give nonnegativity. The zero word is tight at every mask and every probability mixture. With $`(s,t)=(0,1)`$ the value is $`1-j+\binom j2`$. For the other settings it is $`\binom j2`$ or $`j+\binom j2`$. Consequently the zero word and the first setting suffice up to $`k+\binom k2`$ more factors. Keep the negative losses from the zero word at the same vertex, and add singleton and pair inclusion probabilities with the corresponding word indicators as needed.

At each mixture the support on $`C_n+Q`$ equals that on $Q$. For any real affine lift of the sum, take one preimage per word and negative vertex, including losers and repeated sums. The objective attains a finite maximum on the image with a feasible preimage. Finite LP duality gives a support certificate on the lift even for unbounded fibers. The equation terms vanish and the certificate combines the fixed slacks nonnegatively. This proves $`B(n)\le V(C_n)`$ with the same charge for $Q$. No lower bound on $V$ is imported to $B$.

For the fixed-order comparison, use only the [specified extensions](https://github.com/amcnamara/research-complexity/blob/8260d9f6d8e0fdb95caf9871c93a1034d85aece1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) with the [two displayed parts](https://github.com/amcnamara/research-complexity/blob/8260d9f6d8e0fdb95caf9871c93a1034d85aece1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests), at sufficiently large sizes for that layout. Normalize to half the displayed second-part slack. Both linear maps from ambient directions to lists of pure readings have the same image, the restrictions of degree-at-most-two mask polynomials. Indeed the direct slots $`t,tv_i,v_iv_j`$ give the constant, singleton and pair functions up to signs. The old extension has the prescribed mask dependence and a common exposing term. Differences from the second-part zero word realize the direct readings on every relevant moment word. Singletons and doubletons span the relevant moment coordinates by subtraction.

Compose either reading map with a linear section of the other on this common image. Mapping $Q$ this way preserves all readings and supports, hence all deficits at mixtures as well. An affine image costs no extra inequalities. For each image vertex one preimage vertex suffices. Second-part columns give all direct columns by duplication, and in reverse the first part needs only the zero-word negative losses plus one factor for the fixed target slack. This gives $`B\le\widetilde B\le B+1`$ for one order. The comparison allows changing the body, and gives no simultaneous map across orders.

## Segment and first dictionary

Use $`Q=[0,e_{t v_1}-e_{t v_2}]`$, with endpoint parameter $`q=0,1`$. Partition masks by $`d_A=1_{1\in A}-1_{2\in A}`$ into plus, minus and neutral. Write $P$ and $M$ for total plus and minus mass. The pure negative loss is $`1-q`$ on plus, $q$ on minus and zero otherwise. The mixed loss is $`\max(P-M,0)-q(P-M)`$, so $`\Delta=\min(P,M)`$. This includes a tie on the whole segment when $`P=M`$. For one plus and one minus mixed equally the average loss at both zero-word columns drops from $`1/2`$ to zero.

Take as dictionary rows every pure $`S_A`$ and every row $`S_{AB}`$ at the midpoint of a plus mask $A$ and a minus mask $B$. On **all** columns,

```math
 S_A+S_B-2S_{AB}=\mathbf 1 .
```

If $`\Delta\gt0`$, let $`m_{AB}=\lambda_A\lambda_B/\max(P,M)`$. These amounts sum to $`\Delta`$, and their marginals never exceed the corresponding pure weights. Replace mass $`m_{AB}`$ from each of $A$ and $B$ by $`2m_{AB}`$ at their midpoint. The resulting coefficients are nonnegative and subtract exactly $`\Delta\mathbf 1`$ from the average. At zero loss keep the average.

**Why changing signs and directions is forced.** Subtract the zero-word value at the same endpoint from each row. The result reads the target loss. At $`(s,t,V)=(0,1,\varnothing)`$ this is one, so any nonnegative representation of a table row has coefficient sum one. With singleton and doubleton sets the losses then determine all first and second mask moments. At a pure row the singleton moments force every contributing distribution to be that same point mass. At an opposite midpoint, zero losses on both zero-word endpoints exclude all pure plus and minus terms. The sum of the first two singleton moments is one, excluding neutral terms. Among remaining midpoint rows the pair moments involving label one equal half the membership bits of the plus mask on the other labels, and those involving label two give the minus mask in the same way. Each bit is at an extreme, forcing exactly the prescribed midpoint.

Thus in model equation (3), for any pure coefficients and any feasible correction at each such midpoint, necessarily

```math
 v_{AB}=e_A+e_B-2e_{AB}.
```

Each has a private midpoint coordinate. Their differences from one fixed member span a space in $`\ker F^\top`$ of dimension $`\binom{k-2}{r-1}^2-1`$. The displayed interpolation uses only convex combinations of these normalized vectors. Duplicating any dictionary rows preserves the lower bound by adding duplicate coordinates back together. General changes to the dictionary can erase it.

## Second dictionary

Use the pure target losses $`G_A(x)`$ independent of $q$, and two rows $`1-q,q`$ independent of $x$. Take the mask probabilities on the target rows and $`P-\Delta,M-\Delta`$ on the last two. The fixed normalized correction has ones on those two slots and zeros elsewhere. This has width $`\binom kr+2`$ and the segment itself costs two inequalities. Arbitrary other signed objectives are outside both checks.

## Evidence

Run `python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/segment.py` from the repository root. Integer checks for $`r=1,2,3`$ covered 64, 512 and 4,096 distinct relevant word and endpoint columns, respectively. They verify all opposite-pair identities, the distinguishing moments and both formulas at five weight lists per size, including ties and zero subtraction. Unused bits duplicate columns. The continuum, forced coefficients, transfer and fixed-order comparison are hand proofs. No independent review or priority claim.
