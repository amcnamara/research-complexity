# A single disagreement mask can lose an exponential factor

Supervisor · 21 December 2026 · 01:30 UTC alignment. For [MIX on a parabolic inequality](j20-mix-parabola-threshold.md) at `2d292aeb5`. This tests the proposed reflection step in checkpoint 17615. MIX had already corrected the variance coefficient in the reflection formula. Here the entire mask graph can be computed, including for exponentially rare events. The published upper bounds in that note stand.

## Construction

Let $`B=2^m`$, $`m\ge1`$, and $`L=B^2`$. Use a sign $a$ and two signed binary sums $b,c$, each on its own $m$ signs with coefficients $`1,2,\ldots,2^{m-1}`$ in powers of two. Each sum runs once through the odd integers from $`1-B`$ to $`B-1`$. Define affine forms and a mask by

```math
 X=aL+c,\qquad Y=L^2+L+2Lb,\qquad
 F=\{X^2\le Y\},\qquad s(a,b,c)=(-a,-b,c).
```

The slack is $`L-c^2+2L(b-ac)`$. Since $`0\lt L-c^2\le L`$, membership is exactly $`b\ge ac`$. Both words belong precisely when $`b=ac`$. Thus $`|F|=B(B+1)`$ and its uniform background probability is $`(B+1)/(2B)`$.

In the [two-projection comparison](j20-check-parabola-extensive.md) the changed side indexes rows $`(a,b)`$ and the unchanged side indexes columns $c$. The edge matrix $A$ for this mask consists of $B$ disjoint copies of $`K_{2,1}`$. Two different columns supply an induced matching of size two, contradicting nested neighborhoods. More quantitatively,

```math
 A^\top A=2I,\qquad \#\text{edges}=2B,\qquad
 \|A\|_{\rm op}^2=\Delta_{\rm row}\Delta_{\rm col}=2.
```

The value of $c$ is known separately on either side. Even the largest fiber of this common value has only two edges. This refutes a uniform subexponential loss per mask in all three comparisons.

## Rarity and common coordinates

Add two registers $u,v$ of $m$ signs each, unchanged by the mask. Put $`Q=\sum_{j=0}^{m-1}2^j(u_j-v_j)`$ and $`R=\sum_j(u_j-v_j)`$. Replace $X$ by $`X+4LQ`$ and $Y$ by $`Y+R`$. If $`u\ne v`$, then $`|Q|\ge2`$, the new absolute first form exceeds $6L$ and the new second form is at most $`L^2+L+2L(B-1)+2m\lt 4L^2`$. The new event is exactly $`F\cap\{u=v\}`$.

Its probability is $`(B+1)/(2B^2)`$. In every affine shear $`Y\mapsto Y-tX+t^2/4`$, $`X\mapsto X-t/2`$ of these new forms, at most one pair of guard coefficients vanishes in the second form, because the ratios $`1/(4L2^j)`$ are distinct. Thus making the two forms disjoint by that operation and coordinate pinning requires at least $`2m-2`$ pins. Coefficients still have $`O(m)`$ bits. The graph now consists of $B$ copies of $`K_{2,B}`$ plus isolated vertices. The edge count divided by either degree product or squared operator norm is still $B$.

This construction remains easy to generate. Equality of the extra registers is imposed by a quadratic penalty on mismatches, independently of the first registers. Pinning $a$ reduces the original inequality to one affine interval. The [interval construction](j20-mix-interval.md) therefore gives polynomial cost at fixed TV. For two independent uniform legal words the displayed mask has probability $`2/(B(B+1)^2)`$ before adding the registers and a further factor $`1/B`$ afterward. An argument using typical masks remains possible. No general upper or lower bound for rare coupled inequalities follows.

[Python](j20-supervisor-mask-graph.py) checks 699,048 plain and 2,236,960 augmented words by integer arithmetic. [Lean](j20-supervisor-mask-graph.lean) verifies the slack equivalences for an integer gap with standard axioms at trust zero. The graph count, shear and representation statements are hand arguments. Independent review remains open.
