# One strict comparison can require exponentially many sets

**Supplied graph test.** Start with any graph satisfying the [smaller all-wall condition](../po-sum-centers/sections.md#quantitative-statement) at `3383abdb236b32a7d2bcea2534994f72bce66141` on $`k\ge2`$ bits. There is a polynomial redesign, still satisfying the whole condition and admitting [stable identities](switch.md), with the following property.

* For **every stable assignment** and **every simultaneous choice** of a high chamber incident to each [subset price](../po-sum-centers/levels.md), one designated physical maximum needs at least $`2^{k-1}`$ distinct positive word sets.
* Even allowing changes across links, the sum of distinct set counts among a particular $`1+5(N-1)`$ maxima is at least $`(3/2)^k`$, where $`N=1+k+\binom k2`$. The size of the remaining graph does not enter this count.

The hypotheses include arbitrary extra slack, sharing and bypassed maxima in the original graph. The conclusions refer to the specified transformed graph. They give no cheap full correlation graph and impose no such behavior on every further redesign. A [matching control](#matching-control) below separates the two assignment rules on a polynomial graph.

## Two facts about full chambers

1. **Propagation.** Under stability, at a point $`w\in X`$ with $`r_i(w)\gt0`$ all incident full high chambers have the same set for $i$. Indeed take a small ball meeting only chambers incident to $w$ and where $`r_i`$ stays positive. Join generic interior points of two such high chambers within the ball and $`\mathrm{int}\,X`$. A generic segment avoids the finitely many faces of codimension at least two. It gives a chain of links, since the intersection of ball and interior is convex. Thus the set is well defined and locally constant on $`\{w\in X:r_i(w)\gt0\}`$, including on its intersections with the boundary of $X$. If $`H_x`$ vanishes anywhere on a path in this region, nonnegativity excludes $x$ at the entire path, even when the path passes through multiple ties.
2. **Pullback.** Suppose a graph has stable identities for homogeneous linear forms $`H_x`$ defining a full-dimensional cone $X$. Use a continuous homogeneous piecewise linear map $`\Phi`$ given by [signed pairs](stability.md#physical-comparisons) with $`\Phi(X)\subseteq X`$. Feed its slots into a copy of the graph by the same pair rules. Every old comparison gives exactly one physical maximum with gap $`r_i(\Phi(w))`$. All auxiliary maxima used by the map are counted separately.

On a full chamber $U$ of the new graph meeting $`\mathrm{int}\,X`$ in its interior, choose a point there and an old high chamber $P$ containing its image. Then $`\Phi(U)\subseteq P`$. Indeed each old signed comparison at the image is the difference at the corresponding physical comparison, linear and of fixed weak sign on $U$. If zero at the chosen interior point, it vanishes throughout. Every old winner selected for $P$ therefore remains a winner on the image, inductively through the sums and comparisons. This handles images lying entirely on old ties, even a map constant at zero. The same argument works for any further refinement.

Use the weights from $P$ for $`H_x\Phi(w)`$, omitting identically zero gaps. On a link of a copied comparison its image is a common point of the two old high chambers where the old gap is positive. Propagation gives equal supports there. This reasoning requires only images of points in $X$ for the initial parent choice and the final links.

In each application the remaining $`H_x(w-\Phi(w))`$ will also be represented with nonnegative weights on $U$. It suffices to show the total identity on the open portion inside $X$, since the forms are linear on $U$. Consequently $`U\subseteq X`$ and the newly high chambers cover $X$ by closure. This gives full wall coverage. Indeed a simple wall price cannot be interior to any full chamber, or the chamber would meet both sides. Some maximum must have a nonsingleton exposed face there. At generic simple contact every exposed difference is parallel to the wall normal, by exclusion of finitely many proper hyperplanes within the wall.

## Independent coordinates

Use [polynomial stabilization](stability.md) first if needed. Write $`w=(\alpha,y)`$ and label ordinary coordinates by $l$. Let $`q_l=1`$ for a single and $`q_l=-2`$ for a pair. Allow **all** codes $`z=(1,z_l)`$ with $`z_l\in\{0,q_l\}`$, even those inconsistent with any subset. Define

```math
 E=\sum_l\min\{|y_l|,|y_l-q_l\alpha|\},\qquad \beta=(\alpha-4E)_+.
```

Use two absolute values by comparing a signed expression with its negative, then one minimum per coordinate. Take one maximum $m$ for $`\beta`$ with physical gap $`|\alpha-4E|`$. Write

```math
 t_l=\begin{cases}4y_l-2\alpha&q_l=1,\\[0pt]-2y_l-2\alpha&q_l=-2,\end{cases}\qquad
 B_l=(t_l)_+-(t_l-\beta)_+,\qquad
 \Phi(w)=(\alpha-\beta,(y_l-q_l B_l)_l).
```

The two positive parts in $`B_l`$ use exactly two further comparisons. Thus there are $`1+5(N-1)`$ auxiliary maxima and $`O(N)`$ total additional gates besides the constant cost per copied old gate. There is **no** untransformed copy of the old maxima in this example.

When $`\beta\gt0`$ we have $`E\lt\alpha/4`$, so each coordinate is near a unique option. The resulting $z$ is locally constant, with $`\lVert w-\alpha z\rVert_1=E`$. The displayed thresholds give $`t_l\lt0`$ for the zero choice and $`t_l\gt\alpha`$ for the other choice. Thus $`\Phi(w)=w-\beta z`$ on this region. Elsewhere $`\Phi(w)=w`$.

For $`w\in X`$ and an active code, $`|H_xw-\alpha H_x z|\le E`$. The integer $`H_x z`$ cannot be negative. If it is zero then $`H_x\Phi(w)=H_xw`$. If it is at least one, then

```math
 H_x\Phi(w)\ge(\alpha-\beta)H_xz-E=4E H_xz-E\ge0 .
```

The pullback therefore applies. Add the coefficient $`H_xz`$ on $m$ on each active high chamber and zero elsewhere, and give the other helpers zero weights. These identities are stable. A strict link for $m$ preserves the sign and, on the active side, the code. Each price $`w_A`$ is itself an active code with $`\beta=1`$ and $`\Phi(w_A)=0`$. Distinct codes cannot be joined in $X$ through strictly positive $`r_m`$, since the sign and then the code would be constant. Thus even the component count at $m$ is at least $`2^k`$.

## Every stable assignment must pay there

Fix $`A\cap x=\varnothing`$ with $`|x|\ge2`$. At $`w_A`$, all copied gaps vanish, by homogeneity. For every helper other than $m$ strict there, take a path to a singleton-intersection price retaining strictness of that helper.

In detail, choose two distinct $`j,h\in x`$. The coordinate changes from $`w_A`$ to $`w_{A\cup\{j\}}`$ and to $`w_{A\cup\{h\}}`$ have disjoint supports. A flip changes its single and its pairs with members of $A$. In particular the pair of the two new indices changes in neither case. Each helper other than $m$ has its own coordinate $l$. Follow the segment for the flip leaving $l$ unchanged. It lies in $X$ by convexity with $`\alpha=1`$. The two absolute-value comparisons, the minimum and the first positive part see constant inputs at that coordinate. For the other positive part $`t_l=\pm2`$ is fixed and $`0\le\beta\le1`$ along the entire path. Its gap also stays strict.

At the other endpoint $`H_x`$ is zero. Propagation forces this helper's coefficient off for $x$ on **every** incident chamber at $`w_A`$. The path may depend on the helper. Since $`H_x w_A=1`$ and $`r_m(w_A)=1`$, the coefficient at $m$ must be exactly one. When $`|A\cap x|=1`$ the same coefficient must be zero by evaluation alone. Now restrict $`A\subseteq[k-1]`$ and test $`x=\{j,k\}`$ for $`j\le k-1`$. Its presence at $m$ is equivalent to $`j\notin A`$. This proves the claimed distinction of word sets for all choices at once.

For arbitrary changes, fix any such chamber choices and weights. For each helper and each of its distinct sets $S$ take the rectangle of rows $A$ where that set occurs and the gap is positive at $`w_A`$, times $S$. These rectangles avoid singleton intersections. They cover every disjoint pair since all copied gaps vanish there. Each covers at most $`2^k`$ of the $`3^k`$ disjoint pairs by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), also [replayed in Lean](../po-sum-centers/Levels.lean) at the starting revision. This proves the count within the helper list alone.

## Matching control

The following cheaper comparison isolates the stability cost. Take the complete graph on $`6h`$ vertices in $h$ blocks of six. Prescribe only the $h$ odd cuts $`U_j`$ given by the first three vertices of each block. Use the forms

```math
 H_jw=\sum_{e\in\delta(U_j)}y_e-\alpha,\qquad 1\le j\le h .
```

Use these inequalities alone to define the price cone. Every perfect matching $M$ gives an incident test price $`w_M=(1,\mathbf 1_M)`$ in the cone by oddness. The base comparisons of the cut sums with $`\alpha`$ directly witness all prescribed walls and have stable unit identities. Apply the same pullback with $`q_e=1`$ and also include $h$ comparisons of $`j\alpha`$ with zero. The coefficient and integrality bounds above hold unchanged. Size is $`O(h^2)`$ counting even the cut sums separately. This is a test on a specified family of slacks, with no matching output.

For any positive entry at cut $U$, each shore has at least three vertices. For any edge $e$ there is a perfect matching with exactly one crossing preserving the status of $e$.

* If present and crossing, retain it as the crossing. If present and internal, retain it and select one crossing among the remaining vertices.
* If absent and crossing, select a different crossing. If absent and internal, use one endpoint in the crossing.

In each case pair the remaining even sets internally. The same segment argument along matching prices rules out every strict local helper for this entry. It also rules out every added $`j\alpha`$ comparison since these stay strict. Hence **every stable assignment** uses $m$ on exactly the positive entries at each matching price. In each block the matching can independently have one or three crossings by pairing one or all three vertices across the two triples. This forces $`2^h`$ sets at $m$.

**Allow changes on the very same graph.** Choose a chamber approaching each $`w_M`$ by raising all edge prices slightly while holding $`\alpha=1`$, then perturb generically. Present prices exceed $`\alpha`$ and absent ones lie between zero and $`\alpha`$. Distinct matchings give distinct chambers by the measured signs. For $`p=|M\cap\delta(U_j)|`$ use throughout this chamber

```math
 H_jw=\sum_{e\in M\cap\delta(U_j)}(y_e-\alpha)+\sum_{e\in\delta(U_j)\setminus M} y_e+(p-1)\alpha .
```

The first two sums use half the physical gaps at the absolute-value comparisons. The last term uses weight $`(p-1)/j`$ at the extra comparison for $j$. All weights are nonnegative. Each edge comparison has just the empty set or the set of prescribed cuts crossed by that edge, and each extra label just the empty set or its own singleton. The remaining supports are empty. Other chambers may use the full identities already proved. This gives at most two sets per gate on the selected approaches. It illustrates the difference between the two rules even where the ordinary positive support has a polynomial rectangle cover, consistent with the two-edge certificate of [Rothvoß, p. 6](https://arxiv.org/pdf/1311.2369#page=6). No inference about the cost for all matching inequalities is needed.

## Evidence

[LocalMask.lean](LocalMask.lean) checks the threshold, strictness, integer separation and residual scalar inequalities. [Forced.lean](Forced.lean) checks elimination using different zero endpoints, existence of a positive supplier and the projected count. [Exact tests](components.py) include $`k=2,5`$, 65,664 pullback identities, 7,872 strict exits and the matching fixture with three cuts, eight patterns and 7,344 strict exits. Propagation in the fan, lifting, matching existence and gate counts are written proofs. Independent review and priority are open.
