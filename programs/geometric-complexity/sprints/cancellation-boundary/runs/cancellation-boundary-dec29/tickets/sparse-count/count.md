# A superlinear positive price from one aggregate on a sparse mask

**Author consequence of the supervisor's prefix construction.** Fix the [same mask and matching control](mask.md) at `19674b97ec222f6ece36f54263d9b2d1eec783ea`. With $n\ge4$, $N=4\lceil n(n-3)/4\rceil$ and $s=9N/2$, the full old projection $`P_0`$ has dimension $9N$ and a lift with $20N$ inequalities. Appending the single sum $U$ of third products gives $P$ of dimension $D=9N+1$. For every identity of nonempty real polytopes

```math
 P+Q=R
```

and every polyhedral lift of $R$ with $b$ inequalities, at every split $n=t+m$ with $t,m\ge2$,

```math
 \binom b{\lfloor b/2\rfloor}\ \ge\ (m!)^t .
 \qquad (1)
```

In particular $`b\ge t\log_2(m!)`$. At $t=\lfloor n/2\rfloor$ this is $`(1/4-o(1))n^2\log_2 n`$, equivalently $`(1/72-o(1))D\log_2 D`$, by summing logs and comparing with their integral. There is no restriction on the size, presentation or alignment of $Q$. Equations, real coefficients and auxiliary variables are free. Only the projected image must be bounded. The old display itself admits $`Q=\{0\}`$ with linear positive price.

The same lower bound holds when $P$ is an affine image of a face of a target $P'$ with $P'+Q'=R'$. Indeed restrict the identity to maximizing faces at that price and apply the linear part of the readout to all terms, putting its translation on the target and positive sides. A maximizing equation in a lift of $R'$ gives the needed lift. This works repeatedly. It covers invertible changes of coordinates and arbitrary fixed affine output encodings that still supply the target. Adding a common term first or choosing an entirely different pair is allowed. The dimension comparison refers to the actual sparse projection.

## Exposure and every erased coordinate

Use the links, flags, bits and products of [the common dictionary](mask.md#a-common-dictionary). A port is **bound** unless it reads a group edge. In particular every third port is bound. Use the following linear price $A$ with the product part on third ports implemented as $2U$ once.

```math
 A=2\sum_{\rm links} e+\sum_{\rm rows} y
       -\sum_{\rm bound\ ports}(x+y-2xy).
```

Each summand in the last sum uses that port's own bit and flag. The first two terms count exactly the rows making a displayed choice. On any raw generator the deficit $\delta=s-A$ is the number of rows making an unobserved choice, plus the number of bound disagreements. An unobserved pair costs two even if it joins different groups. Any binding failure also costs one. No slack can be hidden in the sum.

At $\delta=0$ both flags of a link coincide and equal one minus its pair indicator. Internal links make all copies in group $i$ share a bit $`X_i`$. A link reading edge $ij$ has a bound source in one group and an unbound reader in the other. Its reader product is $`X_iX_j`$. This includes the cycle link across the last and first groups. The extra first-port link, when present, is internal to the first group and bound at both ends.

Select one copy per group and every reader product, giving the singles and unordered pairs of $`C_n`$, the correlation polytope. Call the selector $\pi$. Every binary input has a unique raw completion at this price. On every link with source in group $i$ the flags are $`X_i`$ and the pair is $`1-X_i`$. Every spare takes its prescribed exit. All unrecorded exits and pairs are zero. The other displayed and erased coordinates follow as follows.

* A bound product equals its bit. Every hidden third product equals its bit and $`U=\sum_i |G_i|X_i`$ where $`G_i`$ is the copy group.
* Nonport bit times exit products vanish except at the prescribed spares, where the bit is the first label's bit. Bit-bit products are singles within groups and the selected pair coordinates across groups.
* In the full triangular reading list the bit rows are constant and the matching row prefixes are sums of the already recovered indicators. The [prefix and reciprocal formulas](../local-classes/fibers.md#exact-dictionary) then give the remaining products and XORs. This last claim uses the earlier mixed chart. It is separate from the combinatorial bound.

All displayed coordinates are affine in the selected singles and products. Conversely the specified assignments satisfy every binding and row choice. Thus both compositions are identity on generators and hence on their hulls. When all inputs vanish, every link is taken and there are no extra completions. In contrast the unrestricted sparse hull has the [hidden fibers](mask.md#exact-fibers-without-prices) already counted.

## A single bounded price for each order list

The [supervisor's construction](../../reports/2026-12-30-025116-prefix-faces.md#independently-ordered-prefixes) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` uses $t$ selector bits $`Y_i`$ and $m$ payload bits $`Z_j`$. Put $`u=\sum_i Y_i`$, $`v=\sum_j Z_j`$, $`p=m^2+1`$. Independently choose an order of the payloads for each selector. Write $`a_i(j)`$ for the position starting at one. The secondary price on $`C_n`$ is

```math
 B=v^2-\sum_{ij}(2a_i(j)-1)Y_iZ_j-p(u-1)^2+p.
```

Expand squares, using singles on the diagonal, **before** pulling back by $\pi$. The coefficients are $p$ on selector singles, $-2p$ on selector pairs, one on payload singles, two on payload pairs and negative odd numbers on cross pairs. If $u\ne1$ the gain is at most $`m^2=p-1`$. If only selector $i$ is on, the selected positions in increasing order are at least $1,\ldots,v$ term by term. Thus the odd weights sum to at least $`v^2`$, with equality exactly for an initial segment. Every order list gives exactly $t(m+1)$ maximizing inputs of value $p$, including all empty and full prefixes. This checks the supervisory input for use here. It is not an independent verdict.

The useful bound on the **raw display**, where $\pi$ need not give consistent monomials away from the face, is

```math
 B(\pi z)\le p(1+\delta).
 \qquad (2)
```

Here $z$ is an arbitrary generator. Mark any group bad if any of its port rows uses an unobserved choice or any bound port there fails. Other groups are good. Let $g$ be the number of selected good groups among the selectors, and $a$ the number of selected bad selectors, using the representative copy for selection. Then $a\le\delta$. Two good groups have consistent copies and the correct product at their reader, even if other groups fail. In particular the price pays the full selector penalty on every good selected pair. The payload singles and pairs contribute at most $`m^2`$ even if all are inconsistent. All remaining pair prices are nonpositive, so

```math
 B(\pi z)\le p(g+a)-p g(g-1)+(p-1)
          =p(1+a-(g-1)^2)+(p-1).
```

This proves (2) if $a\lt\delta$ or $g\ne1$. In the remaining case $a=\delta$, $g=1$. Every defect was spent on a different selected bad selector, so all payload groups are good. Their singles, mutual products and products with the one good selected selector are correct. That selector's odd prices alone pay for their square by the initial-segment inequality. The remaining positive gain is at most $p(1+a)$, proving (2).

Use the single normal

```math
 w=(p+1)A+\pi^\top B,\qquad H=(p+1)s+p .
```

Equation (2) gives $w\cdot z\le H-\delta$. Exactly the $t(m+1)$ prescribed configurations tie at $H$. There is a unit gap on other generators. The aggregate coefficient is $2(p+1)$, independent of the order list. Every magnitude is at most $3(p+1)$. Indeed the primary price has at most three subtractions per bit and the secondary bit bonuses are nonnegative and at most $p$. Readers have no primary product coefficient. All other primary entries have magnitude at most two.

**Sharp multiplier for this prescription.** Take the first two selectors on and all other bits off in the consistent completion. Switch their reading link from both exits to its pair. Only its bound source now disagrees, so $\delta=1$. The selector penalty on that pair disappears and $B(\pi z)=2p$. A multiplier $p$ ties this erroneous generator at $ps+p$. Any smaller multiplier lets it beat the intended winners. This is why the order prices cannot simply be inserted at the original scale.

Each normal, the common mask and the selectors take $O(N\log(2N))$ indexed bits. Direct expansion uses $O(N)$ indexed operations after tabulating ranks. Generator scores have $O(\log(2N))$ bits at these prices. With arbitrary integer secondary prices one may instead scale $A$ by one plus the sum of absolute coefficient values on the selected binary entries, shifting any threshold by that multiplier times $s$. This costs $O(\log(2N))$ extra bits over their maximum precision. All tied inputs then survive exactly. The bounded prices above are an explicit family of witnesses. The lower bound assumes an exact identity of polytopes, without any inference from agreement of support values on only this finite list.

## Incomparable tight sets

For each order list $i$ let $`z_i`$ be the average of its $t(m+1)$ displayed winners at $`w_i`$. If lists $i$ and $j$ differ, take a selector where their orders differ and its first differing position. The prefix through that position in list $j$ differs as a set from the corresponding prefix of $i$. The associated generator loses at least two under $`w_i`$. Thus $`z_j`$ strictly loses to $`z_i`$ under $`w_i`$, by at least $2/(t(m+1))$, even though many other winners can be shared.

For any given $P+Q=R$ choose $`q_i`$ maximizing $`w_i`$ on $Q$. Then $`r_i=z_i+q_i`$ maximizes $`w_i`$ on $R$, and $`r_j`$ still strictly loses there. This is the summand face identity of [Hertrich and Loho, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) with strict witnesses. It does not require a common maximizing choice of $Q$.

Take any preimage of each $`r_i`$ in the positive lift and call its vector of nonnegative slacks $`s_i`$. Let $`T_i`$ be its zero set. If $`T_i\subseteq T_j`$, choose $k\gt1$ so large that $`k s_i\ge s_j`$ componentwise. This is possible since there are finitely many inequalities and wherever the first slack is zero the second is too. Extrapolate the preimages with coefficients $k/(k-1)$ and $-1/(k-1)$ respectively. Equations are preserved and the resulting slack is $`(k s_i-s_j)/(k-1)\ge0`$. Its image strictly improves on $`r_i`$ at $`w_i`$, a contradiction. Thus the tight sets form an antichain.

For completeness, a uniformly ordered list of $b$ indices has a given $j$-element set as a prefix set with probability $1/\binom bj$. At most one member of the antichain can be a prefix set of that list. Summing probabilities proves (1) by the maximum binomial coefficient, equivalently [Sperner's theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SetFamily/LYM.html#IsAntichain.sperner). This incidental counting argument requires no randomness in either formulation. Even counting all subsets suffices for the leading bound.

The logarithm of the face count has sharp order on this display. As in [the supervisor's ceiling](../../reports/2026-12-30-025116-prefix-faces.md#transfers-and-limits), choose $D+1$ generators spanning each nonempty face affinely, repeating as needed. Their average is in its relative interior, since any supporting equality at the average holds on the entire chosen list. Distinct faces therefore have different sums. Each old coordinate has at most $D+2$ possibilities and the aggregate has at most $N(D+1)+1$. Thus the log count is $O(D\log(2D))$. This upper bound is on the counting argument alone.

## Reproduction and scope

[Tight.lean](Tight.lean) proves the slack extrapolation, the central binomial bound from finite slacks, diagonal strictness and the extrapolation optimality condition, the price split given its two bounds, and the one-step false tie. The first three declarations report `propext`, `Classical.choice` and `Quot.sound`, the last only `propext` and `Quot.sound`. The construction and the passage from actual polyhedral lifts to those scalar hypotheses are hand arguments.

[prices.py](prices.py) checks all $250000$ joint states outside the six strictly rewarded spare flags at $n=4$ against each of four order lists. There are two extra ties per list at the smaller multiplier. For $(n,t)=(5,2),(6,3),(6,2)$ it distinguishes $36,216,576$ winner sets, respectively. It samples larger layouts through $n=9$ and tests the one-error certificate on every list. The [supervisor's replay](../../reports/prefix_faces.py) was also run. These are checks of the author consequence and its input.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count
python3 -B "$d/prices.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Tight.lean")
```
