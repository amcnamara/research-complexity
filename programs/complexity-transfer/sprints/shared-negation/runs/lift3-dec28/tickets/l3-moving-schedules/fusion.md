# One scalar from the regional pair and an arbitrary remaining decision

**SPREAD · candidate for reuse.** Fix the [brief](../../../../SPRINT.md) and the full labelled Lift2 ordered split family at `c060812c806717c8acbca153a2de1d39121b3dfc`, including all constants, request order, matching and first-core singleton charge. With $P=16v$ tuple ports, $U$ is upward from coherent binary rows and $V$ downward from common two-entry tables with the local charge equations. Require zero error on these closures, with free gap behavior. Count each physical binary AND, binary OR and unary NOT once, including input complements, with free inputs, constants, fan-out, wires and depth. Use nonuniform circuits. Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$.

Use the [reviewed regional pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` for a fixed allowed logarithmic catalogue. Let $`Z=\{(F_-,F_+)=(0,1)\}`$ on raw inputs as in [the residual definition](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779`. For an arbitrary raw circuit $G$ require only

```math
 G|_{U\cap Z}=1,\qquad G|_{V\cap Z}=0 .
```

No output of the regional pair is supplied to $G$. Give it $k$ NOTs and $u$ binary gates. The conclusion also applies to a whole separator by restriction. Write $N=2^k$.

## Positive production with all thresholds shared

For $`w=\lfloor c\ell\rfloor`$ with the reviewed positive constant $c$, put $`r=\lfloor |x|/w\rfloor`$ and $`m=1+\lfloor P/w\rfloor`$. The thresholds of $2r$, $`2r+F_-`$ and $`2r+F_+`$ together cost $`O(P^{7/2})`$ positive gates. Indeed the pinned [pair construction](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a` produces for each regional test $f$ the unary list for $`|x|+wf`$. At threshold $`(i+1)w`$ this is zero before bin $i$, equals $f$ at bin $i$ and is one after it. Apply the two positive outer formulas directly at this index, guarding by bin thresholds if constants occur. This gives both odd cuts. Even cuts are ordinary bin thresholds. The extra cost is linear in the number of tests times $m$ and fits the bound.

Let $t$ be the actual binary input word of the NOTs of $G$, in topological order, high bit first. The integers $2t$ and $2t+G$ are increasing on the entire cube. Earlier unchanged digits keep the complemented supplies unchanged, so the first differing digit can only rise. For $0\le i\le k$ let $u_i$ count binary gates whose last NOT ancestor has index $i$, with zero for none. Include final-output gates. A simultaneous positive price for both sets of thresholds is

```math
 S_G\le \sum_{i=0}^k 2^i u_i+8Nk . \qquad (1)
```

Cut the NOT outputs. For each possible proposed $k$-bit word $z$ substitute its complemented digits. In layer $i$ reuse the same gate for every proposal with the same first $i$ digits. This is well defined in topological order since each binary input layer is at most $i$. For each proposed word fold through the cut read bits from last to first. With $b$ a read bit, $a$ the complement of the proposed digit and $y$ the tail, the fold step is

```math
 (b\land a)\lor((b\lor a)\land y).
```

Start once at one, once at the cut answer. This gives $`[t\ge z]`$ and $`[2t+G\ge 2z+1]`$ respectively. Through the first disagreement the read bits are genuine. Equal wires there force the answer independently of the tail. With no disagreement the tail is genuine. This is the [ordered comparison](../l3-grid-order/scalar.md#put-a-redesign-into-one-scalar) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736` with sharing by layer.

Now form

```math
\begin{aligned}
 B&=\max\{2t+(2r+F_-),\min\{2t+(2r+F_+),(2t+G)+2r\}\}\\[0pt]
  &=2(t+r)+\big(F_-\lor(F_+\land G)\big).
\end{aligned} \qquad (2)
```

Three unary additions by prefix counting and thresholdwise AND and OR cost $`O((N+m)^2)`$ binary gates. All comparisons use the same physical network. The bit in (2) is correct on both full closures by the reviewed one-sided guarantees. The total positive size, number of values and maximum positive chain height obey

```math
 S_B\le S_G+O(P^{7/2}+(N+m)^2),\qquad
 M\le2(N+m-1),\qquad H\le N+m-1 . \qquad (3)
```

Indeed the bit is one along every positive chain. Also $`H=\Omega(P/\ell)`$ since adding all other ports above one coherent row traverses that many bins.

## Grid, activated switches and literal costs

Use the [seven-rank order](../l3-many-levels/paths.md#fixed-comparison) and [coupled sweeps](../l3-many-levels/switches.md) through `0079027df0c55f4d355b505175fe9be5f99a1d14`. The side observation can be $B$ alone. Including exact rank as an additional coordinate preserves the upper bound. On a charged positive-to-negative step with nondecreasing $B$, the integer half must strictly rise. Therefore

```math
 F(B)\le N+m-1,\qquad F_0=\lceil(D-1)/7\rceil=\Theta(P) . \qquad (4)
```

Here $D$ is the old crossing incidence count. The arbitrary decoder seeing the supplied codes can ignore the old selector. Select the integer half by binary search on even cuts and gate the odd cuts by leaf flags, at most $`6\cdot 2^{\lceil\log_2(N+m-1)\rceil}`$ gates including $`\lceil\log_2(N+m-1)\rceil`$ NOTs. If requiring the old codes and optimal level count as well, the [grid price](../l3-grid-order/scalar.md#pay-for-the-supplied-code) adds $`O(P^7+P(N+m))`$ gates to (3).

Every moving trial on **every permitted schedule** now changes the scalar upon switch deletion, since it goes from $U$ to $V$. At a fixed trial both words belong to $U$. Let $f_q$ be the fixed probability and $\Delta_q$ the average positive part of the conditional moving probability minus the fixed one, as in the coupled sweeps. The moving probability equals one even conditionally. With $T$ padding steps and $C$ bounding times per switch in each piece, their equation (13) gives

```math
 \sum_{q\lt T}\Delta_q=T-\sum_{q\lt T} f_q
 \ge T-2C(H-1) . \qquad (5)
```

Uniform translations and the two initial row laws are unchanged. For $N=o(P)$ the right side is $T-o(P)$ with $T=\Theta(P)$. Thus **any** schedule with a constant fractional deficit in this sum would already exclude this special producer. Sublinearity is a stronger test useful for the general grid.

| Signed budget $`u+k\le P^8`$ | Height ceiling | Sufficient positive price, also allowing the full grid |
|---|---|---|
| $`k\le\ell-L+O(1)`$ | $`O(P/\ell)`$ | $`O(P^9/\ell)`$ |
| $`k\le\ell-L/2+O(1)`$ | $`O(P/\sqrt\ell)`$ | $`O(P^9/\sqrt\ell)`$ |
| $`\ell-k\longrightarrow\infty`$ | $o(P)$ | $o(P^9)$ |

All three fit the literal ninth power eventually. At the eighth power a sufficient test is $`\sum_i 2^i u_i\le(1-\delta)P^8`$ for fixed $\delta\gt0$, since the remaining terms are $o(P^8)$. This includes $u=O(P^7)$ in all three rows. An arbitrary signed cap of $P^8$ by itself gives no such slack in (1). One can use a general degree $a$ in (1), with source term at most $`2^kP^a`$ and the same separate additive costs. No logarithmically growing exponent is hidden here.

For the **signed upper direction** the [reviewed residual merge](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` gives $h+3$ NOTs and $`(2\lceil\log_2(h+1)\rceil+3)u+O(P^{7/2})`$ total gates, with $`h=\max(k,\lceil\log_2 m\rceil)`$. Thus a residual circuit at either of the first two scales transfers at the same NOT scale to the full task at $P^8$ when $`u+k=o(P^8/L)`$. At saturation this guarantee is only $`O(P^8 L)`$. The positive conversion (1)–(3) bypasses the signed merge in the lower-bound implication. It supplies no such residual circuit.

For the **lower direction**, exclusion of a constant fractional grid loss for *all* $P^9$ producers with $`H\le A P/\sqrt\ell`$, for one positive constant $A$, would give at least $`\ell-L/2-O(1)`$ NOTs for both signed tasks at $P^8$. Take the constant in the forbidden signed count sufficiently negative to fit this ceiling. With every fixed $A$ the excess over $`\ell-L/2`$ tends to infinity. The corresponding all-constant exclusion at $`P/\ell`$ gives an unbounded excess over $`\ell-L`$. Exclusion along every sublinear-height subsequence would give $`\ell-O(1)`$. These are implications, equally applicable on any specified subsequence where the exclusions hold. They are separate from the supplied $`\ell-L-O(1)`$ lower bound under induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. **No unrestricted improvement is established by this conversion.**

## A sweep wholly inside the remaining promise

There is also a direct residual version for the reviewed logarithmic regions. Choose the minimum piece scale $`b\ge\lceil\ell^2\rceil`$, still $o(P)$, and keep all occupied groups, translations, switch choices and their two coupled sweeps. In one **unoccupied** group pin an internal edge to one at both ends for the entire padding. Such a group exists for sufficiently small occupation constant. The graph has $2v$ edges and only $D/2$ cross groups, while the occupied groups touch at most a sufficiently small constant times $v$ edges by the localization bounds. No crossing rank or padding time is lost. The exterior now has this one bit in its coherent baseline. This variant changes a constant in the padding, whereas (2)–(5) work on the original schedule verbatim.

For a response at one endpoint, the affine point there requires that edge to be one. The opposite endpoint contributes a direction, hence requires zero on the edge, or the zero boundary already requires zero. Thus $F_-=0$ on all these words. Every positive has $F_+=1$. On a moving deletion the active system with all switches closed has a solution on any of the tested regions by the [small-set solvability](../l3-observation-height/installation.md#on-the-actual-tuple-vertices) at `128979c9f3766ebd265e26e2909f9d77a3f79d3b`, since a region has $O(\ell)$ vertices. It fixes all exterior incidences of the active piece to zero. Outside the active piece the other words contain their chosen rows and the modified padding row. They agree on the common boundary. Hence even on the negative $F_+=1$. This puts the paired words in $Z$, also when adding padding to compensate a rank or filling a transition as in the parent. The same fixed-sweep chains have this property.

The direct residual tag $2t+G$ therefore satisfies (5) in this variant, using its height on the relevant positive words. Its positive height even on the full host is at most $2N$. This argument does not assume a residual answer on all of $U,V$ and does not require the ordered signed merge. Pinning one endpoint alone would not suffice for the response obstruction.

## Checks

[Fusion.lean](Fusion.lean) checks the fusion identity, splice implication, range, order, parity fall and the pinned incidence contradiction. [fusion.py](fusion.py) tests arbitrary cut networks and nonconstant regional tests selected by raw weight bins. It checks six legal splice cases, 10,752 circuit words, 390,144 cuts, equality of the count of shared cut copies with (1)'s layer sum, and monotonicity on 32,256 cube edges. These checks leave the physical embeddings, source constructions and asymptotic consequences to the cited inputs and hand arguments.
