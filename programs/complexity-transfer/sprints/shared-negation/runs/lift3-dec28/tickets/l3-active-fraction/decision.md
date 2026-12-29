# Can a signed bank maintain enough active hits?

**MERGE · reuse · candidate handback.** There is a conditional conversion to $16P$ pairs at the literal cap and a decision obstruction even with the reviewed rank windows and extra signed signals. On a hard restriction one can avoid the requested active fraction altogether. No all-residual bank with a growing saving has been obtained. Neither unrestricted midpoint changes.

Keep the [fixed experiment](order.md#exact-cost-of-using-the-two-counts). Fix the Lift2 labelled ordered split family, every request, match and tree, and the first-core singleton charge. At $P=16v$ require a deterministic answer on both full closures $U,V$, accepting every superset of a coherent row and rejecting every subset of an admitted table column. The gap is free. Count all physical binary AND and OR gates and unary NOTs including input complements. Shared gates cost once. Wires, fan-out, constants, inputs and depth are free. The cap is $`P^8`$. Write $`\ell=\log_2P`$, $`L=\log_2\ell`$. Use both reviewed regional outputs on the actual rank, with $`m_0=1+\lfloor P/w_0\rfloor=\Theta(P/\ell)`$ levels and $`k_0=\lceil\log_2 m_0\rceil`$. Write $X,Y$ for the two required signs on their disagreement.

## Main obstruction to the conversion

Under simultaneous induced packing, full-alphabet Index lifting and connected rational Tseitin degree, [the simultaneous ranks theorem](ranks.md) gives

```math
       \lambda\,2^k+\ell\sum_j(r_j+1)2^{u_j}=\Omega(P). \qquad (1)
```

Here is exactly which decisions are excluded. Use raw weight and **any fixed number** of affine dimension sums over bounded vertex groupings, including the reviewed 64-cycle grouping. Give the decoder any positive outputs ordered whenever **all** those scores rise by at least $`\lambda`$ between opposite required residual signs, in either direction. This includes arbitrary contents gated to overlapping bands of width at most $`\lambda`$, even a correct answer at every individual weight. Include the reviewed regional cuts and polynomially many positive filters each rejecting all $Y$ or accepting all $X$. Allow additional raw signals anywhere in the decision DAG. For each group $j$ of $`r_j`$ such signals take $`u_j`$ NOTs containing their NOT ancestors and closed under those ancestors. The inputs and outputs of those NOTs may also be used. Every raw-to-answer path must meet the indicated outputs. Charge all gates and count $k$ physical NOTs overall. The [actual variation inequality](bypasses.md#interleaved-gates-and-actual-variations) can be stronger than this sufficient estimate on the side signals.

The proof fixes a hard product with a long compensating prefix, including one hard task inside the chosen setting. For each possible change in several scores at once it reserves independent switches of that type on exterior zero-star words. Removing rare sites and pruning before installing the product ensures such switches exist. A failure can then raise **every** score by the prescribed amounts while preserving all side comparisons at many centers. These are actual residual words. Their order forces distinct physical NOT-input integers. Comparisons for one extra signal use only its own NOT ancestors. A later gate in the same group can otherwise hide an earlier change.

* With $`1\le\lambda\le\ell`$ and the sum in (1) at most a sufficiently small constant times $`P/\ell`$, the lower bound is $`\ell-\log_2\lambda-O(1)`$. This gives the lower midpoint at $`\lambda=O(\sqrt\ell)`$ and excludes **every unbounded saving** for constant lag, including widths seven and eight together. This holds at any fixed polynomial degree by selecting the hard block constant for that degree. It also rules out the gains on any subsequence in this class.
* At constant lag a full decision at $`\ell+O(1)`$ is immediate from the gated one-weight answers in [the weight calculation](bypasses.md#hypotheses-and-consequence) by selecting raw weight. At lag seven the positive fixed-window answers for the reviewed selector can all be bought separately for $`O(P^7)`$ gates. For the width-eight implementation use the [actual prior scope](checks.md#scope-of-earlier-work). Merely copying every width-eight answer gives only an $`O(P^8)`$ estimate.
* Both terms of (1) are [matched separately on the stated restriction](ranks.md#scaling-matches-and-scope). Constantly many extra signals give $`\ell-\log_2\lambda+O(1)`$ NOTs there. Splitting a shared rank selector after $u$ NOTs and exporting just the fine cuts gives $`(r+1)2^u=\Theta(P/\ell)`$ and $`\ell-L+O(1)`$ NOTs, including growing splits. Both constructions reject all $V$ but cover only the specified positives. A correct unrestricted implementation need not admit a cut with small second term.

## What suffices for the full upper goals

Let $`1\ll g\le\ell`$, $`M=\lfloor P/g\rfloor`$. The [law test](toll.md) allows a shared positive library of $`s_0=o(P^8)`$ gates. A trial adds $`s_i`$ gates, has price $`c_i=\max(1,s_i/S)`$ for $`1\le S=o(P^6)`$ and supplies raw positive bits $`B_i\le A_i`$ with hit $`D_i=A_i-B_i`$. For **every** pair of laws $`\mu,\nu`$ on $X,Y$ it would suffice to find a trial with

```math
         P(\mu D_i-2\nu D_i)-16g\,\mu B_i\ge c_i .
```

The [stronger level conclusion](toll.md#test-class-and-quantifiers) uses a variable charge. For each pair of laws and **every** function $`t:X\to[0,16g]`$ with $`\mu(t^2)\le1`$, ask for a trial with

```math
         P(\mu D_i-2\nu D_i)-32g\,\mu(tB_i)\ge c_i(1-\mu(t^2)).
```

Either test gives one common mixture after thinning. Sample $`4096P^2`$ trials once and fix a list working on the entire promise. Subtract the largest negative hit count in the threshold locations and round the two lists together to $16P$ pairs. Their counts $a,b$ satisfy $a=b$ on every $Y$ and $`a-b\ge 1+\lfloor b/M\rfloor`$ on every $X$. The second test also gives $`a-b\ge1+(b/M)^2/8`$. This uses no supplied label or controller. It costs $`s_0+O(P^2 S+P^4)=o(P^8)`$ gates including the counts. For $q$ disjoint conflicts, [one fused selector](order.md#full-decision-at-the-literal-price) takes $`\lceil\log_2(m_0+q)\rceil`$ NOTs. The original $`k_0`$ is included through $`m_0`$. The $`O(P^{7/2}+(m_0+q)^2)`$ further gates fit.

| Sufficient input on every required law | NOT bound up to additive constants | Midpoint choice of $g$ | At $`g=\ell`$ |
|---|---|---|---|
| Linear veto charge | $`\ell-\log_2 g+\log_2\log_2 g`$ | $`\sqrt\ell\,L`$ | $`\ell-L+\log_2 L`$ |
| Quadratic veto charge | $`\ell-\log_2 g`$ | $`\sqrt\ell`$ | $`\ell-L`$ |
| [Convex profile](profiles.md) with exponent $`\alpha\gt 1`$ | $`\ell-\log_2 g`$ | $`\sqrt\ell`$ | $`\ell-L`$ |

Every divergent $g$ gives an unbounded conditional gain. [Intermediate growth](profiles.md#level-count) interpolates these estimates, with a triple logarithm of $g$ at $`\alpha=1`$. With $`S=O(P^a)`$ and $`s_0=O(P^c)`$ the sampling argument works at each fixed degree above $`\max(a+2,c,4)`$. The implications hold on exactly the supplying orders. [The converse from a signed source](unequal.md#converse-from-a-signed-source-and-what-it-costs) can require a ninth power when the source saturates the cap. No unbounded full gain is established at another degree or along a subsequence.

## First failure and a bypass

1. [Minimum slots](order.md#a-test-by-disjoint-intervals) distinguish the last unpaired positive. With $`q^*`$ the most positives in an alternating chain of required count vectors, an order-preserving active recoding needs exactly $`u_{q^*}`$ slots for $`u_0=0`$, $`u_{i+1}=u_i+1+\lfloor u_i/M\rfloor`$. This applies even to arbitrary false hits when opposite signs never coincide in the two counts. [The dual](dual.md) and [unequal prices](unequal.md) already defeat the law requirement on the ordered outputs of a dense signed large-task controller. A separate raw matching test breaks those links.
2. [The grid bound](spread.md) allows **every raw input** in every positive pair. On a typical common path of $`h=\Theta(P/\ell)`$ hard successes and $`\Theta(P)`$ carrier settings, at least $`\Omega(h)`$ slots must each hit somewhere on $`\Omega(hg/(\log_2 g)^2)`$ settings, or $`\Omega(hg)`$ under the quadratic condition. Thus $O(h)$ settings per hit, even with $o(h)$ unrestricted exceptions, exclude every growing $g$. [The matching construction](tiles.md) handles simultaneous switches. [The interpolated price](profiles.md#a-second-scale-imposed-by-the-data-path) also identifies a discrete cutoff from the hard data direction.
3. [Conditioning both bits](escape.md) instead gives the smallest possible order $O(h)$ of maximum hit support on this restriction while leaving just **one** hit on the last positive. All earlier labels may have fired. There are still only $O(h)$ disjoint conflicts, even in the version with a false hit on every negative. The earlier signed-mask prices survive with shared gates. Merely knowing that the matching label is correct is insufficient. An earlier signal can survive on a negative and cause equal profiles.

**Decision.** Retain the interval receiver, conditional masks and calibrated trial test. The missing upper input is coverage on arbitrary residual laws, or separation by the last true signals on arbitrary required words. The missing lower input is a restriction on all cheap designs forcing small side variation. A distinct next test is whether the union of overlapping signed score cells admits a cheap test of the last true index when earlier signals can survive on negatives outside their cells. [Evidence and reproduction](checks.md) separate prior similarities, proof inputs, finite checks and Lean coverage. No new independent verdict is claimed.
